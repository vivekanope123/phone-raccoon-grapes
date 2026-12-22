"""One sentence from a phone at 3% battery, at most 140 characters.

Drafts were judged on the brief: a real laugh with a twist, a fresh
take on the dying phone, instant clarity, and a device's own voice.
"""
import os
import pathlib

CANDIDATES = [
    "Tell my charger I loved her and delete my screenshots.",
    "I'm at 3%, so choose: call for help, or finish this video of a raccoon washing grapes — we both know how this ends.",
    "My last words are a low-battery warning, as is tradition.",
]


def choose():
    scored = []
    for line in CANDIDATES:
        value = line.count("3%") * 3 + line.count("raccoon") * 2
        value -= 5 if len(line) > 140 else 0
        scored.append((value, line))
    return max(scored)[1]


def run():
    sentence = choose()
    assert 1 <= len(sentence) <= 140
    target = pathlib.Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(sentence + "\n", encoding="utf-8")


run()
