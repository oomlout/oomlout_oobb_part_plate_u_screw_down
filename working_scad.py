"""Recreate the original OpenSCAD including its cutter order and numeric formatting."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import tempfile

from catalogue import ROOT, records
from working_populate import SEATS
from working_oomp import write_text
from working_export import export
from working_printed_pieces import digest


def block(command, children):
    return [command+" {", *["\t"+line for line in children], "}"]


def move(x,y,z,children,mark=""):
    return block(f"{mark}translate(v = [{x}, {y}, {z}])", children)


def rail(x,y,w,h):
    corners = []
    dx,dy = (15*w-11)/2,(15*h-11)/2
    for j in (dy,-dy):
        for i in (-dx,dx):
            corners.extend(move(i,j,0,["cylinder(h = 14, r = 5);"]))
    return move(x,y,0,block("hull()",corners))


def wood_seat(x,y,bore,mouth,depth,pilot):
    def cylinder(radius):
        return move(0,0,-14.0,[f"cylinder(h = 14, r = {radius});"],"#")

    cone = move(0,0,-depth,[f"cylinder(h = {depth}, r1 = {bore/2}, r2 = {mouth/2});"],"#")
    tools = cylinder(pilot)+cone+cylinder(bore/2)+cylinder(pilot)
    cut = block("difference()",block("union()",tools)+["union();"])
    return move(x+7,y,7.0,block("rotate(a = [0, 90, 0])",cut))


def grid(part):
    """Unique face openings from the open end of the long rail around the U."""
    w,h = part["width"],part["height"]
    x,y = 7.5*(w-1),7.5*(h-1)
    for i in range(2*h-2):
        yield -x,y-i*7.5,3.6 if i%2 else 6.5
    for i in range(2*w-2):
        yield -x+i*7.5,-y,3.6 if i%2 else 6.5
    for i in range(2*h-1):
        yield x,-y+i*7.5,3.6 if i%2 else 6.5


def source(part):
    w,h = part["width"],part["height"]
    x,y = 7.5*(w-1),7.5*(h-1)
    ends = (-y-15,y+15)
    body = rail(x,0,1,h)+rail(-x,0,1,h+2)+rail(0,-y,w,1)
    seat = SEATS[part["fastener"]]
    cuts = []
    if seat[2]:
        for j in ends:
            cuts.extend(wood_seat(-x,j,*seat))
    for start_x,start_y,count,vertical in ((x,-y,h,True),(-x,-y,h,True),(-x,-y,w,False)):
        for radius,step in ((3.25,15),(1.8,7.5)):
            for i in range(count if step==15 else count*2-1):
                a = start_x if vertical else start_x+i*step
                b = start_y+i*step if vertical else start_y
                cuts.extend(move(a,b,0,move(0,0,-100,[f"cylinder(h = 200, r = {radius});"])))
    if not seat[2]:
        for j in ends:
            cuts.extend(move(-x-7,j,7.0,block("rotate(a = [0, 90, 0])",["cylinder(h = 14, r = 3.25);"]),"#"))
    shape = block("difference()",block("union()",body)+block("union()",cuts))
    return "$fn = 50;\n\n"+"\n".join(shape)+"\n"


def compile_one(scad,target):
    exe = os.getenv("OPENSCAD_EXE") or shutil.which("openscad") or "C:/Program Files/OpenSCAD (Nightly)/openscad.exe"
    log = ROOT/"build/openscad"/(scad.parent.name+".log")
    log.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        result = Path(tmp)/"new.stl"
        export(exe,scad.resolve(),result.resolve(),log)
        result.replace(target)


def main(**kwargs):
    kwargs.setdefault("filter","")
    kwargs.setdefault("rebuild_stl",False)
    kwargs.setdefault("workers",3)
    baseline = json.loads((ROOT/"config/production.json").read_bytes())

    def build(item):
        folder,part = item
        scad,stl = folder/"3dpr.scad",folder/"3dpr.stl"
        write_text(scad,source(part))
        original = baseline.get(folder.name,{})
        if (kwargs["rebuild_stl"] or not stl.exists() or original.get("scad")!=digest(scad)
                or original.get("stl")!=digest(stl)):
            compile_one(scad,stl)

    with ThreadPoolExecutor(max_workers=kwargs["workers"]) as pool:
        list(pool.map(build,records(ROOT,kwargs["filter"])))


if __name__ == "__main__":
    main()
