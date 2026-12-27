# Screw-down U 5 x 5 - M4 wood screw

<!-- workshop:start -->
[Print project](working.3mf) · [Print layout](3dpr.stl)

**Before you print** — The pictured M4 version has a 46 mm gap. Check that the screw heads sit below the inside face and leave room to insert the driver.

[Recreate this exact design](README_AI.md) · [Project overview](../../readme.md)
<!-- workshop:end -->

[All sizes](https://github.com/oomlout/oomlout_oobb_part_plate_u_screw_down#choose-a-size) | [STL](3dpr.stl) | [Bambu P1S](working.3mf) | [OpenSCAD](3dpr.scad) | [Piece 1](part_1/) | [Label](label_oomp.svg)

![Angled and top views of Screw-down U 5 x 5 - M4 wood screw](3dpr_presentation.png)

## Check the fit

The plate measures **74 x 104 x 14 mm** nominally. The straight gap is **46 mm** and the short arm reaches 60 mm from the inside edge of the crossbar.

Two horizontal mounting holes run through the long rail on **90 mm centres**, halfway through the 14 mm thickness. Each bore is 5.75 mm across. The countersink opens to 10.8 mm and is 3.9 mm deep.

The M4 model has a wider bore than the M5 model (5.75 vs 5.50 mm). Check both the shank and head before choosing.

![Face and side hole positions](holes.svg)

The broad faces have 13 through holes of 6.5 mm on a 15 mm grid and 12 intermediate holes of 3.6 mm. [Hole coordinates in mm](holes.csv) use the grid centre as X and Y zero and the print bed as Z zero. The X rows in the CSV describe the two side mounts.

## Print and mount

1. Print **one plate** flat as saved. The P1S project uses a 0.4 mm nozzle, 0.2 mm layers and PLA in slot 1. Check the slice for bridging inside the two horizontal holes.
2. Remove any loose strands and test both holes with the intended hardware. You need two fasteners of the **M4 wood screw** type. Choose the length and thread to suit the support. Hardware is separate.
3. Orient the U as in the drawing. Put the flat outer face of the long left rail against the support. Mark both centres through the extended ends and prepare the support for your hardware.
4. Feed each fastener from the inner face towards the support, from +X to -X. Start both before tightening evenly. Stop if the plastic begins to distort.
5. Check that the rail sits flush and that the opening and grid remain clear.

[Editable record](../../config/part_details/oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra/working.yaml) | [OOMP record](working.yaml) | [Print inventory](plates.yaml)
