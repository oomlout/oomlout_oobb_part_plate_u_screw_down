"""Generate the selector, dimension tables and individual fitting guides."""
from pathlib import Path
from catalogue import ROOT, config, records
from working_diagram import coordinates, diagram, table
from working_oomp import PROJECT, write_text
from working_populate import dimensions, NAMES, SEATS, title


def row(part):
    folder = f'https://raw.githubusercontent.com/oomlout/{PROJECT}/main/parts/{part["id"]}'
    return dict(id=part["id"],width=part["width"],height=part["height"],depth_mm=14,
                fastener=part["fastener"],**dimensions(part),guide=part["link_github"],
                stl=folder+"/3dpr.stl",project=folder+"/working.3mf",holes=folder+"/holes.csv")


def guide(part):
    d = dimensions(part)
    name = NAMES[part["fastener"]]
    seat = (f'The countersink opens to {d["mouth_mm"]:g} mm and is {d["seat_depth_mm"]:g} mm deep.'
            if d["seat_depth_mm"] else 'The bolt holes are straight. Allow room for the heads and a matching thread or nuts.')
    caution = ""
    if part["fastener"] in ("m4_screw_wood","m5_screw_wood"):
        caution = "\nThe M4 model has a wider bore than the M5 model (5.75 vs 5.50 mm). Check both the shank and head before choosing.\n"
    if part["width"]==2:
        caution += "\nOnly 1 mm separates the rails. Check for fused edges after printing.\n"
    return f"""# {title(part)}

[All sizes](https://github.com/oomlout/{PROJECT}#choose-a-size) | [STL](3dpr.stl) | [Bambu P1S](working.3mf) | [OpenSCAD](3dpr.scad) | [Piece 1](part_1/) | [Label](label_oomp.svg)

![Angled and top views of {title(part)}](3dpr_presentation.png)

## Check the fit

The plate measures **{d["width_mm"]} x {d["height_mm"]} x 14 mm** nominally. The straight gap is **{d["gap_mm"]} mm** and the short arm reaches {d["reach_mm"]} mm from the inside edge of the crossbar.

Two horizontal mounting holes run through the long rail on **{d["mount_pitch_mm"]} mm centres**, halfway through the 14 mm thickness. Each bore is {d["bore_mm"]:g} mm across. {seat}
{caution}
![Face and side hole positions](holes.svg)

The broad faces have {d["m6"]} through holes of 6.5 mm on a 15 mm grid and {d["m3"]} intermediate holes of 3.6 mm. [Hole coordinates in mm](holes.csv) use the grid centre as X and Y zero and the print bed as Z zero. The X rows in the CSV describe the two side mounts.

## Print and mount

1. Print **one plate** flat as saved. The P1S project uses a 0.4 mm nozzle, 0.2 mm layers and PLA in slot 1. Check the slice for bridging inside the two horizontal holes.
2. Remove any loose strands and test both holes with the intended hardware. You need two fasteners of the **{name}** type. Choose the length and thread to suit the support. Hardware is separate.
3. Orient the U as in the drawing. Put the flat outer face of the long left rail against the support. Mark both centres through the extended ends and prepare the support for your hardware.
4. Feed each fastener from the inner face towards the support, from +X to -X. Start both before tightening evenly. Stop if the plastic begins to distort.
5. Check that the rail sits flush and that the opening and grid remain clear.

[Editable record](../../config/part_details/{part["id"]}/working.yaml) | [OOMP record](working.yaml) | [Print inventory](plates.yaml)
"""


def selector(items,settings):
    lookup = {(p["width"],p["height"],p["fastener"]):p for _,p in items}
    example = settings["example_id"]
    if not any(f.name==example for f,p in items):
        example = items[0][0].name
    lines = ["# OOBB screw-down U plates","",
             "Use the two ends of the long rail to fasten a U plate to a support. The broad face carries a 15 mm OOBB grid. Each design prints in one piece, 14 mm thick.","",
             "[Choose a size](#choose-a-size) | [Dimensions and downloads](sizes.csv) | [Combined P1S projects](output/main/) | [Rebuild](CATALOGUE_BUILD.md)","",
             f"[![Example plate with extended mounting rail](parts/{example}/3dpr_presentation.png)](parts/{example}/)","",
             "## Choose a fastener","",
             "Match your hardware to the two side holes. The M4 bore is wider than the M5 bore in the original files. The M6 option has no countersink.","",
             "Mount | Bore (mm) | Mouth (mm) | Seat depth (mm)","---|---:|---:|---:"]
    for key,(bore,mouth,depth,_) in SEATS.items():
        lines.append(f"{NAMES[key]} | {bore:.2f} | {mouth:g} | {depth:g}")
    lines.extend(["","## Choose a size","",
                  f"Choose a gap, then a mounting pitch and fastener. Each of the {len(items)} links opens a fitting guide with its own STL, 3MF, OpenSCAD file and hole drawing.","",
                  "Width counts grid centres across the crossbar. Height (H) counts centres up the short arm. Reach starts at the inside of the crossbar. Pitch is the distance between mounting screws. Dimensions are in mm.","",
                  " | ".join(f'[{15*w-29} mm gap](#width-{w})' for w in sorted({k[0] for k in lookup})),""])
    for w in sorted({k[0] for k in lookup}):
        lines.extend([f"### Width {w}","",f"**{15*w-29} mm gap** across the straight section. Outside width {15*w-1} mm."+
                      (" Check that the narrow slot prints clear." if w==2 else ""),"",
                      "H | Dimensions (mm) | Mount","---|---|---"])
        for h in sorted({k[1] for k in lookup if k[0]==w}):
            cells = []
            for key in SEATS:
                p = lookup.get((w,h,key))
                cells.append(f'[{key[:2].upper()}](parts/{p["id"]}/)' if p else "-")
            lines.append(f"**{h}** | {15*(h+1)} pitch, {15*(h-1)} reach, {15*(h+2)-1} long | "+" / ".join(cells))
        lines.append("")
    lines.extend(["## Fitting the plate","",
                  "Print flat and test the two horizontal holes. Put the outer face of the extended rail against the support and drive the two fasteners from the inside. Check head clearance and choose the length for your support. The size guides show the orientation and seat profile.","",
                  "Dimensions describe the CAD files. Check a print against your hardware before mounting. No physical fit or load rating has been established.","",
                  "[Browse by taxonomy](navigation_oobb/) | [Build and verification](CATALOGUE_BUILD.md)",""])
    return "\n".join(lines)


def main(**kwargs):
    root = Path(kwargs.get("root",ROOT))
    selected = kwargs.get("filter","")
    items = records(root,selected)
    rows = []
    for folder,part in items:
        rows.append(row(part))
        write_text(folder/"holes.csv",coordinates(part))
        write_text(folder/"holes.svg",diagram(part))
        write_text(folder/"README.md",guide(part))
    if not selected:
        write_text(root/"sizes.csv",table(rows))
        write_text(root/"readme.md",selector(items,config(root)))


if __name__ == "__main__":
    main()
