# Screw-down U plate data

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/README.md) · [Part notes](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/README_AI.md) · [Edit inputs](config/part_details/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/working.yaml) · [Resolved record](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/working.yaml) · [Populated record](parts_source/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/working.yaml)

Full ID `oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra`

Input | Value
---|---
`width` | `5`
`height` | `5`
`depth` | `14`
`fastener` | `m4_screw_wood`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Check the horizontal seat diameter and screw entry side in the hole map. Confirm that the screw length suits the actual stock. The pictured M4 version has a 46 mm gap. Check that the screw heads sit below the inside face and leave room to insert the driver.

[Layout SCAD](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/3dpr.scad) · [Layout STL](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/3dpr.stl) · [Printer project](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/working.3mf) · [Plate assignments](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/plates.yaml) · [First of 1 indexed pieces](parts/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

The [catalogue build](CATALOGUE_BUILD.md) reads [part definitions](config/part_details/) and produces one full taxonomy record per design. The double underscore separates the depth and fastener in each original ID. The M4 and M5 bore sizes differ from their nominal screw diameters.

The generated [size table](sizes.csv) includes mounting pitch, seat dimensions and direct file links. Each design has a single piece under part_1. The active navigation uses [full taxonomy](navigation_oobb/oobb/part/plate_screw_down_u/). The older name-based navigation and hardware entries are historical.

[Verification](working_verify.py) compares the designs with the face and side holes, indexed pieces, editable print projects and links. Slice reports are stored in the individual and combined plates.yaml files.
