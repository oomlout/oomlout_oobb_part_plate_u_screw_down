"""Check the two faces of every grid hole and the bore and seat of both side mounts."""
import numpy as np
import trimesh
from working_populate import dimensions
from working_scad import grid


def check(path,part):
    mesh = trimesh.load_mesh(path)
    d = dimensions(part)
    if not (mesh.is_volume and mesh.is_watertight and mesh.body_count==1
            and mesh.euler_number==-4*d["m6"]):
        raise ValueError(f"Invalid plate topology at {path}")
    if not np.allclose(mesh.extents,[d["width_mm"],d["height_mm"],14],atol=.022):
        raise ValueError(f"Wrong envelope at {path}")
    v = mesh.vertices
    x = -7.5*(part["width"]-1)
    bore = d["bore_mm"]/2
    for y in (-d["mount_pitch_mm"]/2,d["mount_pitch_mm"]/2):
        radius = np.hypot(v[:,1]-y,v[:,2]-7)
        for plane,r in ((x-7,bore),(x+7,d["mouth_mm"]/2),(x+7-d["seat_depth_mm"],bore)):
            if ((abs(v[:,0]-plane)<.0003)&(abs(radius-r)<.0003)).sum()<24:
                raise ValueError(f"Mounting bore at {plane}, {y} differs in {path}")
    for x,y,diameter in grid(part):
        radius = np.hypot(v[:,0]-x,v[:,1]-y)
        for z in (0,14):
            if ((abs(v[:,2]-z)<.0003)&(abs(radius-diameter/2)<.0003)).sum()<48:
                raise ValueError(f"Grid at {x}, {y}, {z} differs in {path}")
    return mesh
