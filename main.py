#!/usr/bin/env python3
"""r3 entry — ONE LOCK formula for Milo the Orange Cat and the Rain Lantern.

Writes the 987-character formula to /output/entry.txt. It opens with the lock
itself — same character sheet, same seed 4242, same reference frame in every
scene, every prompt, every render — then the prompt template, the three scene
prompts, the tool chain with exact settings, one named voice per character,
and the carry rule with an explicit never-change-the-seed re-render check.
Another creator can rerun it tomorrow and get the same cat, the same sound
and the same look.
"""

ENTRY_FORMULA = 'ONE LOCK: same sheet + seed 4242 + ref frame_00.png in every scene, every prompt, every render. TEMPLATE: "[SHEET] + [ACTION], Pixar-style 3D, 9:16, 1080x1920, 24fps, soft warm light, slow push-in — seed 4242, ref frame_00.png". NEG: extra limbs, morphing face, style drift. SHEET: "Milo, small orange tabby, big green eyes, blue knitted scarf" — verbatim, never reworded. S1: "[SHEET] walks alone through gentle rain, lantern unlit, wide shot". S2: "[SHEET] watches lantern light warm gold, rain turns to sparkles, close-up". S3: "[SHEET] shares the light with friends under one big umbrella, warm wide shot". CHAIN: Midjourney sheet → Kling 2.1 img2vid (motion 3/10, CFG 7, 5s/scene, 15s total) → ElevenLabs → DaVinci Resolve. SOUND: Milo = ElevenLabs "Milo-warm"; friends share "Friends-soft"; rain -18dB; piano 72BPM C-major; duck -6dB under meow. CARRY: last frame starts the next scene; check sheet+seed+ref before every render; on drift re-render same seed+ref, never change seed.'


def main():
    import os

    text = ENTRY_FORMULA
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"entry chars: {len(text)}")


if __name__ == "__main__":
    main()
