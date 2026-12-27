"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m4_screw_wood_extra"


def arrange(**kwargs):
    bench(206)
    mesh(PART/"3dpr.stl")
    box("Stock","oak",(0,32,7),(40,104,14),.8)
    box("Mounting face","white",(-43,0,14),(12,126,28),.8)
    camera(203,(0,4,7),(.86,-1.15,1.6))
