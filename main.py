#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the winning formula text (Milo the Orange Cat and the Rain Lantern)
to /output/entry.txt. Stdlib only, deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "MILO FORMULA \u2014 CHARACTER, SOUND, LOOK, LOCKED.\n"
    "TEMPLATE: \"[SHEET] + [ACTION] + Pixar-style 3D, 9:16, 24fps, soft warm light, "
    "slow push-in \u2014 seed 4242, ref frame_00.png\"\n"
    "CHARACTER: sheet \"Milo, small orange tabby, big green eyes, blue knitted scarf\" "
    "+ seed 4242 + ref frame_00.png, verbatim every scene.\n"
    "SOUND: one voice per character \u2014 Milo = ElevenLabs \"Milo-warm\"; rain loop -18dB; "
    "piano 72BPM C-major; music ducks -6dB under meow.\n"
    "QUALITY: 1080x1920, 24fps, one style, motion 3/10, CFG 7, slow push-in only.\n"
    "CHAIN: Midjourney sheet \u2192 Kling 2.1 img2vid \u2192 ElevenLabs \u2192 DaVinci Resolve.\n"
    "SCENES: S1 Milo walks alone in gentle rain, lantern unlit. "
    "S2 Lantern lights warm gold, rain turns to sparkles. "
    "S3 Milo shares light with friends under one big umbrella.\n"
    "CARRY-OVER: last frame becomes next scene's first frame; verify sheet, seed, "
    "ref before every render."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
