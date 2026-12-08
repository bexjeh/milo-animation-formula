"""Milo Animation Formula entrypoint.

Writes the 998-character entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.
The gate allows 1 to 1000 characters; the length guard in main() enforces it.
"""

import os

ENTRY = (
    "MILO LOCK - paste at the start of every shot: Milo, small orange tabby, "
    "amber eyes, white chest patch, cream belly, pink nose, short tail, dark "
    "tip; same size, same coat, same 3/4 view, every scene. Never reword the "
    "cat. Palette: wet indigo street, warm amber lantern glow. Sound: steady "
    "rain, soft piano, lantern hum.\n"
    "STORY: lost in rain > finds the lantern > lights it > its glow warms "
    "the street.\n"
    "FORMULA: [LOCK] + [SCENE] + [ACTION] + [LIGHT] + [SOUND]. Camera: "
    "eye-level, slow push-in, 35mm.\n"
    "WORKFLOW: 1 Lock sheet + seed 7. 2 Storyboard 6 scenes. 3 Image-to-video "
    "(Kling), seed 7, CFG 7, 24fps, 16:9. 4 Upscale + denoise (Topaz). "
    "5 Grade in DaVinci: teal shadows, amber highlights. 6 Mix in Audacity: "
    "rain -18dB, piano -14dB, hum 220Hz, master -14 LUFS. 7 Continuity check: "
    "cat, glow, rain match last frame.\n"
    "SCENES: 1 Rainy street, Milo shelters under awning. 2 Alley, lantern "
    "dark. 3 Milo nudges lantern. 4 First spark. 5 Glow spreads, rain "
    "softens. 6 Lantern lit, Milo asleep in warm light."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry text must be 1 to 1000 characters, got %d" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
