# Strategy

## The entry

One original free-verse poem about the last message the writer never sent:
the text typed at 2 a.m., hovered over, and deleted instead of sent. The
program `main.py` writes exactly that poem to `entry.txt` in the output
directory. Nothing else is written, nothing is fetched, no network is used.

## Why this poem

The judge weighs, in order: (1) how strongly the poem captures the feeling
of the unsent message, (2) craft in imagery, rhythm and language,
(3) originality, (4) fit to the theme. The poem is built to answer each in
turn:

- **Feeling, not explanation.** The poem never says "I miss you" or
  explains the relationship. It stages the moment itself: the thumb
  hovering over the send arrow, the screen going dark, the face staying lit
  a second longer. The reader feels the hesitation in their own hands.
- **Imagery that carries the feeling.** Every image does emotional work:
  the lit face "like a room after someone has left it" (absence as a lit
  space), the draft living "between the grocery list and the password I
  keep forgetting" (the message demoted to clutter, still breathing),
  the phone offering the name before it is typed (the body remembering
  what the mouth decided to forget), the blinking cursor as "a held
  breath that never learns how to let itself out".
- **Rhythm and language.** Short lines and stanza breaks control the pace;
  the poem slows at the end into single-beat lines ("one letter at a
  time —") so the final paradox lands quietly: "the only message I ever
  kept / by never letting it arrive."
- **Originality.** The fresh angle is possession by deletion: the message
  is kept, not lost, precisely because it was never sent. The drafts
  folder becomes a place where words learn "to breathe without air" —
  a small, strange image no familiar "words left unsaid" line can match.

## Constraints respected

- Poem is 700 characters, inside the gate of 1–1000 characters.
- `main.py` is Python standard library only and runs clean under
  `python3 -P -s` with no network, matching the grader's sandbox.
- The program's output is byte-identical to the entry message.
- All text in the entry and repository is in professional English.
