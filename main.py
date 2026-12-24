#!/usr/bin/env python3
"""One Image Prompt That Always Works.

Writes a two-line text to /output/entry.txt:
  line 1 - a reusable image-generation prompt (<=140 chars for the whole
           file, gate: 1-140 chars) that works for any subject;
  line 2 - the one concrete visual detail the prompt forces.

The prompt is a template: replace [subject] with anything - a chipped
enamel mug, a cat, a paperback, a camera - and the scene still holds,
because the forced detail (raindrops beading on the window glass) belongs
to the setting, not to the subject. No generic quality words
(beautiful, stunning, realistic, 8k, masterpiece) - only concrete nouns.
"""

import os

LINE_1 = (
    "A [subject] on a rain-streaked windowsill at dusk, "
    "raindrops beading on the glass, cold grey light"
)
LINE_2 = "Raindrops beading on the window glass"

BANNED = ("beautiful", "stunning", "realistic", "highly detailed",
          "8k", "masterpiece")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE_1 + "\n" + LINE_2
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.count("\n") == 1, "entry must be exactly two lines"
    assert all(word not in text.lower() for word in BANNED), "banned word"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
