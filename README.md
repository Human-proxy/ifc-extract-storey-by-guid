# IFC Extract Storey

A simple Python script to extract a single building storey from an IFC file by GUID.

Based on the [SplitByBuildingStorey](https://github.com/IfcOpenShell/IfcOpenShell/blob/v0.6.0/src/ifcpatch/ifcpatch/recipes/SplitByBuildingStorey.py) recipe from IfcOpenShell, modified to extract a single storey instead of splitting all storeys.

## Requirements

```bash
pip install ifcopenshell
```

## Usage

```bash
python extract_storey.py <ifc_path> <ifc_guid> <output_path>
```

### Example

```bash
python extract_storey.py "model.ifc" "3oNUEdk1b8uQcmzkYdTH93" "output.ifc"
```

## Flags

| Flag | Description |
|------|-------------|
| `--remove-redundant` | Removes redundant elements from the output. Produces a cleaner file but takes longer to run. |

### Example with flag

```bash
python extract_storey.py "model.ifc" "3oNUEdk1b8uQcmzkYdTH93" "output.ifc" --remove-redundant
```


## License

GNU Lesser General Public License v3 — see [LICENSE](LICENSE) for details.

Original work Copyright (C) 2020, 2021 Dion Moult  
Modifications Copyright (C) 2026, Milan

## Acknowledgements
Developed during an internship at [IRP](https://www.irp.nl)