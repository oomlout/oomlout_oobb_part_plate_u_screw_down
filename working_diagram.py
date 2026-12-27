"""Face grid and transverse mount drawings in millimetres."""
import csv
import io

from working_populate import dimensions
from working_scad import grid


def table(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def coordinates(part):
    rows = []
    for x,y,bore in grid(part):
        rows.append(dict(axis="Z",x_mm=x,y_mm=y,z_mm=7,bore_mm=bore,mouth_mm=bore,seat_depth_mm=0))
    d = dimensions(part)
    for sign in (-1,1):
        rows.append(dict(axis="X",x_mm=-7.5*(part["width"]-1),y_mm=sign*d["mount_pitch_mm"]/2,
                         z_mm=7,bore_mm=d["bore_mm"],mouth_mm=d["mouth_mm"],seat_depth_mm=d["seat_depth_mm"]))
    return table(rows)


def diagram(part):
    d = dimensions(part)
    x,y = 7.5*(part["width"]-1),7.5*(part["height"]-1)
    height = d["height_mm"]
    scale = min(390/d["width_mm"],376/height)
    ink,teal,gold = "#243a3b","#407c78","#edaf4d"
    elements = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 540" width="940" height="540">',
                '<title>Face grid and side mounting holes. Dimensions in mm.</title>',
                '<rect width="940" height="540" fill="#f6f4ef"/>',
                f'<g fill="{ink}" font-family="Arial,sans-serif" font-size="19">']

    def label(a,b,text,size=19):
        elements.append(f'<text x="{a}" y="{b}" font-size="{size}" text-anchor="middle">{text}</text>')

    def bar(a,b,w,h):
        elements.append(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="5" fill="{teal}"/>')

    def circle(a,b,r,fill):
        elements.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{fill}"/>')

    label(235,38,"Top view   /   +Y up, +X right",22)
    label(685,38,"Long rail   /   looking from +X",22)
    elements.append(f'<g transform="translate(235 265) scale({scale})">')
    bar(-x-7,-y-22,14,height)
    bar(x-7,-y-7,14,height-30)
    bar(-x-7,y-7,2*x+14,14)
    for a,b,r in grid(part):
        circle(a,-b,r/2,"white" if r>4 else gold)
    for j in (-y-15,y+15):
        elements.append(f'<path d="M {-x-13} {j} h 26" stroke="{ink}" stroke-dasharray="2 1" stroke-width=".8"/>')
    elements.append('</g>')
    label(235,489,f'{d["gap_mm"]} mm clear between rails')
    label(235,517,'White  6.5 mm     /     Gold  3.6 mm')
    elements.append(f'<g transform="translate(665 265) scale({scale})">')
    bar(-7,-height/2,14,height)
    for j in (-y-15,y+15):
        circle(0,j,d["mouth_mm"]/2,gold)
        circle(0,j,d["bore_mm"]/2,"white")
        elements.append(f'<path d="M 9 {j} H {92/scale}" stroke="{ink}" stroke-width="{1.6/scale}"/>')
    elements.append('</g>')
    span = (y+15)*scale
    elements.append(f'<path d="M757 {265-span} v {span*2}" stroke="{ink}" stroke-width="1.6"/>')
    label(820,272,f'{d["mount_pitch_mm"]} mm')
    label(685,489,f'Bore  {d["bore_mm"]:g} mm')
    label(685,517,(f'Seat  {d["mouth_mm"]:g} mm wide, {d["seat_depth_mm"]:g} mm deep'
                   if d["seat_depth_mm"] else "Straight through both ends"))
    return "\n".join(elements+["</g>","</svg>",""])
