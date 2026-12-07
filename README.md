# One Lock: Milo, Seed 4242, One Lantern

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/ChristaNavisa/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/ChristaNavisa/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for **Best AI Video Formula for Animation — Lock Character, Sound & Quality**
(`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`) on
[make.fun](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

`main.py` writes one repeatable AI-animation formula (987 characters) to
`/output/entry.txt`. It opens with the lock itself — the same Milo sheet, seed
4242 and reference frame in every scene, every prompt, every render — then the
prompt template, a negative prompt, a literal prompt for each of the three
scenes of *Milo the Orange Cat and the Rain Lantern*, the tool chain with exact
settings, one named voice per character (Milo is ElevenLabs "Milo-warm", the
friends share "Friends-soft"), and the carry rule: the last frame starts the
next scene, and on drift the scene is re-rendered with the same seed and ref —
the seed never changes.

What changed from r2: the lock leads instead of sitting in the middle, the
friends get a named shared voice (r2 left them silent), and the re-render rule
is explicit. Same Milo, same seed, same lantern — one lock, one look.

Run: `python3 main.py` (stdlib only, deterministic).
