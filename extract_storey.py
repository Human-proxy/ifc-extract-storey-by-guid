# IfcPatch - IFC patching utility
# Copyright (C) 2020, 2021 Dion Moult <dion@thinkmoult.com>
# Modifications Copyright (C) 2026, Milan van Dongen
# Developed during an internship at IRP
# Adapted to extract a single storey by GUID instead of splitting all storeys.
# Licensed under GNU Lesser General Public License v3
# https://www.gnu.org/licenses/lgpl-3.0.html

import ifcopenshell
import ifcopenshell.util.element
import argparse

parser = argparse.ArgumentParser(description='Extract a single storey from an IFC file by GUID')
parser.add_argument('ifc_path', help='Path to the IFC file')
parser.add_argument('ifc_guid', help='GUID of the storey to extract')
parser.add_argument('output_path', help='Path for the output IFC file')
parser.add_argument('--remove-redundant',
                    action='store_true',
                    help='Remove redundant elements (slower but cleaner output)')
args = parser.parse_args()


def is_in_storey(element, storey):
    return (
        element.ContainedInStructure
        and element.ContainedInStructure[0].RelatingStructure.is_a('IfcBuildingStorey')
        and element.ContainedInStructure[0].RelatingStructure.GlobalId == storey.GlobalId
    )

old_ifc = ifcopenshell.open(args.ifc_path)
old_ifc.src = args.ifc_path
old_ifc.file = old_ifc

storey = old_ifc.by_guid(args.ifc_guid)

if storey is None:
    print(f"Error: No storey found with GUID {args.ifc_guid}")
    exit(1)
if not storey.is_a('IfcBuildingStorey'):
    print(f"Error: GUID does not point to a storey but to a {storey.is_a()}")
    exit(1)

elements = ifcopenshell.util.element.get_decomposition(storey)

new_ifc = ifcopenshell.file(schema=old_ifc.file.schema)
if old_ifc.file.schema == 'IFC2X3':
    elements = old_ifc.by_type('IfcProject') + old_ifc.by_type('IfcProduct')
else:
    elements = old_ifc.by_type('IfcContext') + old_ifc.by_type('IfcProduct')
inverse_elements = []

for element in elements:
    if element.is_a('IfcElement') \
            and not is_in_storey(element, storey):
        element.Representation = None
        continue
    if element.is_a('IfcElement'):
        styled_rep_items = [i for i in old_ifc.traverse(element) if i.is_a('IfcRepresentationItem') and i.StyledByItem]
        [new_ifc.add(i.StyledByItem[0]) for i in styled_rep_items]
    new_ifc.add(element)
    inverse_elements.extend(old_ifc.get_inverse(element))

for inverse_element in inverse_elements:
    new_ifc.add(inverse_element)

if args.remove_redundant:
    for element in new_ifc.by_type('IfcElement'):
        if not is_in_storey(element, storey):
            new_ifc.remove(element)



new_ifc.write(args.output_path)




