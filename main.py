#!/usr/bin/env python3
"""MILO FORMULA entry generator — writes the locked character/sound/look formula to /output/entry.txt. Seed 4242 is locked for every scene so Milo's look stays identical."""

ENTRY = """MILO FORMULA — CHARACTER, SOUND, LOOK, LOCKED.
TEMPLATE: "[SHEET] + [ACTION] + Pixar-style 3D, 9:16, 24fps, soft warm light, slow push-in — seed 4242, ref frame_00.png"
CHARACTER: sheet "Milo, small orange tabby, big green eyes, blue knitted scarf" + seed 4242 + ref frame_00.png, verbatim every scene.
SOUND: one voice per character — Milo = ElevenLabs "Milo-warm"; rain loop -18dB; piano 72BPM C-major; music ducks -6dB under meow.
QUALITY: 1080x1920, 24fps, one style, motion 3/10, CFG 7, slow push-in only.
CHAIN: Midjourney sheet → Kling 2.1 img2vid → ElevenLabs → DaVinci Resolve.
SCENES: S1 Milo walks alone in gentle rain, lantern unlit. S2 Lantern lights warm gold, rain turns to sparkles. S3 Milo shares light with friends under one big umbrella.
CARRY-OVER: last frame becomes next scene's first frame; verify sheet, seed, ref before every render."""

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
