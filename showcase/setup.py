"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_screw_down_u_5_width_5_height_14_mm_depth__m6_bolt_extra"


ASSETS = ROOT / "showcase/models"


def arrange(**kwargs):
    bench(210)
    mesh(PART/"3dpr.stl")
    mesh(ASSETS/"slider.stl","yellow",(0,34,0))
    mesh(ASSETS/"upright.stl","dark",(-37,0,7),(0,-90,0))
    for y in (-45,45):
        hardware("bolt30",(-23,y,7),(0,90,0))
        hardware("nut6",(-43,y,7),(0,-90,0))
    camera(214,(0,10,7),(.73,-1.17,1.55))
