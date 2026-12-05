#!/usr/bin/env python3
"""The Message I Never Sent.

Writes one original poem about the last message the writer never sent
to ``entry.txt`` in the output directory.

The grader runs this program with no third-party packages and no network
access, so it relies only on the Python standard library. The output
directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment variable and
defaults to ``/output``. The program writes only the poem -- no extra files.
"""

import os
from pathlib import Path

POEM = """I typed it at 2 a.m., thumb hovering
over the blue arrow, and then I didn't.
The screen went dark. My face stayed lit
a second longer, like a room
after someone has left it.

It lives now where nothing lives:
in drafts, between the grocery list
and the password I keep forgetting —
three lines that learned to breathe
without air.

My phone still offers your name
before I finish typing it, as if
my hands remember what my mouth
decided to forget.

Some nights I open the draft
and watch the cursor blink,
a held breath that never learns
how to let itself out.
I press delete instead of send
and swallow the words again,
one letter at a time —
the only message I ever kept
by never letting it arrive."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
