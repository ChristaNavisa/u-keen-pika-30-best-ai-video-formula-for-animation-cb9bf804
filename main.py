#!/usr/bin/env python3
"""Milo formula entry — writes the locked three-scene formula to /output/entry.txt.

One template, one sheet, one seed (4242) and one reference frame, applied
scene by scene with a literal prompt per scene, so another creator can rerun
it tomorrow and get the same cat, the same sound and the same look.
"""

LINES = (
    'MILO FORMULA — THREE SCENES, ONE LOCK, ONE STYLE.',
    'TEMPLATE: "[SHEET] + [ACTION], Pixar-style 3D, 9:16, 24fps, soft warm light, slow push-in — seed 4242, ref frame_00.png". NEG: extra limbs, morphing face, style drift.',
    'SHEET: "Milo, small orange tabby, big green eyes, blue knitted scarf" — verbatim every scene, seed 4242, ref frame_00.png.',
    'S1 PROMPT: "[SHEET] walks alone through gentle rain, lantern unlit, wide shot". S2: "[SHEET] watches lantern light warm gold, rain turns to sparkles, close-up". S3: "[SHEET] shares the light with friends under one big umbrella, warm wide shot".',
    'WORKFLOW: Midjourney sheet → Kling 2.1 img2vid (1080x1920, 24fps, motion 3/10, CFG 7, 5s/scene, 15s total) → ElevenLabs → DaVinci Resolve.',
    'SOUND: one voice per character — Milo = ElevenLabs "Milo-warm"; rain -18dB; piano 72BPM C-major; duck -6dB under meow; friends silent.',
    'CARRY: last frame starts the next scene; check sheet+seed+ref before every render, re-render on drift.',
)

ENTRY_TEXT = "\n".join(LINES)


def main():
    import os
    assert 1 <= len(ENTRY_TEXT) <= 1000, len(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"entry chars: {len(ENTRY_TEXT)}")


if __name__ == "__main__":
    main()
