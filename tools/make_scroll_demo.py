"""Slices the ChatGPT room picture (tools/art_sources/uroom_full_v3.webp, untouched) into LEFT | MIDDLE | RIGHT screens
for the Scroll Lab demo. The pictures are only cut apart (white divider lines removed), never repainted.
Writes Assets/Resources/Art/demo_left|mid|right.bytes and Assets/Resources/Levels/scroll_demo.txt"""
import os
from PIL import Image
HERE = os.path.dirname(__file__)
ART = os.path.join(HERE, "..", "Assets", "Resources", "Art"); LEVELS = os.path.join(HERE, "..", "Assets", "Resources", "Levels")
im = Image.open(os.path.join(HERE, "art_sources", "uroom_full_v3.webp")).convert("RGB")      # one 2000x667 picture: toilet side | bath wall | vanity side
H = im.height
CUT1, CUT2 = 582, 1422                                                                    # centres of the two corner columns
left = im.crop((0, 0, CUT1, H)); mid = im.crop((CUT1, 0, CUT2, H)); right = im.crop((CUT2, 0, im.width, H))
for name, p in (("demo_left", left), ("demo_mid", mid), ("demo_right", right)):
    p.save(os.path.join(ART, name + ".bytes"), format="PNG", optimize=True)
widths = [left.width, mid.width, right.width]
FLOOR = 606          # where a kitten's feet stand: just in front of the wall/floor line (~333) on the floor band
total = sum(widths)
pts = [(x, FLOOR, 1.0, 1.0) for x in range(24, total - 23, 40)]
txt = f"""// Scroll Lab DEMO: ChatGPT picture v3 cut at its two corner columns into LEFT | BACK | RIGHT (flat head-on placeholder art)
size {H}
screen demo_left {widths[0]}
screen demo_mid {widths[1]}
screen demo_right {widths[2]}
kitten 2.1
speed 70
count 8
spawn_gap 1.6
""" + "\n".join(f"r {x:.1f} {y:.2f} {s:.3f} {f:.3f}" for x, y, s, f in pts) + "\n"
open(os.path.join(LEVELS, "scroll_demo.txt"), "w", newline="\n").write(txt)
print(widths, total, len(pts), "route points")
