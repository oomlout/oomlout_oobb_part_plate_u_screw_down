"""Editable U plate definitions. Width and height count usable grid centres."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent

# Bore diameter, outer seat diameter, countersink depth and legacy cutter radius.
SEATS = {
    "m3_screw_wood": (4.25, 7.5, 3, 2.0),
    "m4_screw_wood": (5.75, 10.8, 3.9, 2.6),
    "m5_screw_wood": (5.5, 11, 4.2, 2.25),
    "m6_bolt": (6.5, 6.5, 0, None),
}
NAMES = {key: key[:2].upper() + (" bolt" if key=="m6_bolt" else " wood screw") for key in SEATS}


def title(part):
    return f"Screw-down U {part['width']} x {part['height']} - {NAMES[part['fastener']]}"


def dimensions(part):
    w, h = part["width"], part["height"]
    bore, mouth, seat, _ = SEATS[part["fastener"]]
    holes = 2*h + w - 2
    return dict(width_mm=w*15-1, height_mm=(h+2)*15-1, gap_mm=(w-1)*15-14,
                reach_mm=(h-1)*15, mount_pitch_mm=(h+1)*15, bore_mm=bore,
                mouth_mm=mouth, seat_depth_mm=seat, m6=holes, m3=holes-1)


def identity(width, height, fastener):
    # Keep the original leading underscore in the final taxonomy segment.
    return f"oobb_part_plate_screw_down_u_{width}_width_{height}_height_14_mm_depth__{fastener}_extra"


def definition(path):
    data = yaml.safe_load(path.read_bytes())
    w,h,style = data["width"],data["height"],data["fastener"]
    if not all(type(v) is int and v >= 2 for v in (w,h)) or style not in SEATS:
        raise ValueError(f"Invalid grid or screw option at {path}")
    if path.parent.name != identity(w,h,style) or data["depth"] != 14:
        raise ValueError(f"Wrong folder or depth at {path}")
    spec, = data["printed_pieces"]
    if (spec != dict(index=1, role="plate", quantity=1, plate=1, slot=1, source="3dpr")
            or any(type(spec[key]) is not int for key in ("index","quantity","slot","plate"))):
        raise ValueError(f"Expected one print on plate 1 at {path}")
    if set(data) != {"width","height","depth","fastener","printed_pieces"}:
        raise ValueError(f"Unexpected design field at {path}")
    pieces = []
    pieces.append(dict(spec, name=title(data)))
    data.pop("printed_pieces")
    data.update(name="plate_screw_down_u", thickness=14, classification="oobb", type="part",
                size="plate_screw_down_u", color="", manufacturer="", part_number="",
                description_main=f"{w}_width_{h}_height_14_mm_depth", description_extra=f"_{style}_extra",
                full_rotations=[0,0,0],full_shift=[0,0,0])
    fields = ("oobb","part","plate_screw_down_u",f"{w}_width",f"{h}_height","14_mm_depth",f"_{style}_extra")
    for i, field in enumerate(fields,1):
        data[f"taxonomy_{i}"] = field
    data["oobb_details"] = dict(oobb_name="plate_screw_down_u",width=w,height=h,depth=14,
                                screw_radius=style,printed_pieces=pieces)
    return data


def definitions(**kwargs):
    root = Path(kwargs.get("root",ROOT))
    selected = kwargs.get("filter","")
    parts = []
    for path in sorted((root/"config/part_details").glob("*/working.yaml")):
        if selected in path.parent.name:
            parts.append(definition(path))
    if not parts:
        raise ValueError(f"No screw-down plates match {selected!r}")
    return parts


if __name__ == "__main__":
    from working_oomp_populate import main
    main()
