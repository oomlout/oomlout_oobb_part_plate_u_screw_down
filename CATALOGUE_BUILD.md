# Build the screw-down U catalogue

Start with the [size picker](readme.md) or the [dimension table](sizes.csv). Each design has one flat print and two side mounts. Width and height count the grid centres along the crossbar and short arm. Both extended ends belong to the same long rail.

## Run from the repository root

Use Python 3.12 with the OOMP modules from [oomlout_oomp_version_5](https://github.com/oomlout/oomlout_oomp_version_5) and their usual OOBB and Roboclick dependencies importable. Install OpenSCAD Nightly with Manifold, Blender and, for slicing, Bambu Studio. Use PATH or the OPENSCAD_EXE, BLENDER_EXE and BAMBU_STUDIO_EXE environment variables.

~~~powershell
python -m pip install -r requirements-catalogue.txt
python -B -m unittest discover -s tests
python action_make_all.py --filter oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra --slice
python action_make_all.py --slice
python -B working_verify.py --require-slice
~~~

The filtered command rebuilds matching designs, their navigation leaves and their render records. Run the full command after any change for the size picker, combined projects and complete coverage checks. Set --workers 1 to reduce parallel work. The Blender stage caps workers at two. The --slice flag runs Bambu Studio and records validation in plates.yaml. Without it the build retains existing slice checks for identical project hashes.

## Change a design

1. Copy a [definition](config/part_details/) to a new full ID. Edit width, height and fastener together with the folder name. Keep the double underscore before the fastener, the 14 mm depth and the single printed piece. The four screw options and their actual bore and seat diameters live in [working_populate.py](working_populate.py).
2. Run make-all on that ID and inspect the drawing and the horizontal bores. The large face holes are on a 15 mm pitch. The 14 mm wide rails leave 15 x (width - 1) - 14 mm clear. The long rail extends 15 mm past each end of the grid, so the mounting pitch is 15 x (height + 1) mm.
3. Run the full build and review the generated files. The current release covers 2 to 8 on each axis and all four mounts. Update the coverage test deliberately when extending the catalogue.

## Reproduction and release checks

The populate and OOMP stages write parts_source, then materialise parts, labels and catalogue metadata. OpenSCAD source is generated from the definition. The [production checksums](config/production.json) identify the original ASCII STL and SCAD pairs. A matching pair keeps its original STL. Missing, changed or new pairs are compiled to binary STL. Use --rebuild-stl to force this for every selected design. Different exporters may triangulate a surface differently.

The build checks the face grid, both side seats, volume topology, bed placement, 3MF meshes and per-piece files. The renderer uses the shared OOBB studio style. Each part_1 folder carries an indexed copy, label codes and preview. Short links depend on the separate OOMP redirect index. The direct downloads work independently.

The [combined files](output/main/) each contain up to nine selectable plates. These are alternatives. Print one copy of the size you need. Slicer checks cover toolpaths and plate warnings. Test the real screw fit and support separately.
