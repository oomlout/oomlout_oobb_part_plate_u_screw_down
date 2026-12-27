"""Browse by full taxonomy. Leave the historical name-based tree alone."""
from pathlib import Path
import shutil
from catalogue import ROOT, records
from working_oomp import write_text
from working_printed_pieces import digest


def leaf(root,part):
    return root/"navigation_oobb"/Path(*(part[f"taxonomy_{i}"] for i in range(1,8)))


def main(**kwargs):
    root = Path(kwargs.get("root",ROOT))
    selected = kwargs.get("filter","")
    for folder,part in records(root,selected):
        path = leaf(root,part)
        prefix = "../"*len(path.relative_to(root).parts)
        write_text(path/"oomp_id.txt",folder.name+"\n")
        write_text(path/"README.md",f'# {part["name_proper"]}\n\n[Guide and print project]({prefix}parts/{folder.name}/) | [STL](3dpr.stl)\n')
        target = path/"3dpr.stl"
        if not target.exists() or digest(target)!=digest(folder/"3dpr.stl"):
            shutil.copyfile(folder/"3dpr.stl",target)
    if not selected:
        write_text(root/"navigation_oobb/README.md",
                   "# Screw-down U plates\n\n[Size picker](../readme.md) | [Browse by width and height](oobb/part/plate_screw_down_u/)\n")


def generate_navigation(parts):
    main(root=Path(parts).parent)


if __name__ == "__main__":
    main()
