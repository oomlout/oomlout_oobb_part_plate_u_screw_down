# Screw-down U plate data

The [catalogue build](CATALOGUE_BUILD.md) reads [part definitions](config/part_details/) and produces one full taxonomy record per design. The double underscore separates the depth and fastener in each original ID. The M4 and M5 bore sizes differ from their nominal screw diameters.

The generated [size table](sizes.csv) includes mounting pitch, seat dimensions and direct file links. Each design has a single piece under part_1. The active navigation uses [full taxonomy](navigation_oobb/oobb/part/plate_screw_down_u/). The older name-based navigation and hardware entries are historical.

[Verification](working_verify.py) compares the designs with the face and side holes, indexed pieces, editable print projects and links. Slice reports are stored in the individual and combined plates.yaml files.
