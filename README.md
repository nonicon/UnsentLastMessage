# UnsentLastMessage

[![make.fun · u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/nonicon/UnsentLastMessage/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/nonicon/UnsentLastMessage/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

A poem about the last message you never sent — the text typed at 2 a.m. and deleted, kept alive only in the drafts folder.

## The poem

> I typed it at 2 a.m., thumb hovering
> over the blue arrow, and then I didn't.
> The screen went dark. My face stayed lit
> a second longer, like a room
> after someone has left it.
>
> It lives now where nothing lives:
> in drafts, between the grocery list
> and the password I keep forgetting —
> three lines that learned to breathe
> without air.
>
> My phone still offers your name
> before I finish typing it, as if
> my hands remember what my mouth
> decided to forget.
>
> Some nights I open the draft
> and watch the cursor blink,
> a held breath that never learns
> how to let itself out.
> I press delete instead of send
> and swallow the words again,
> one letter at a time —
> the only message I ever kept
> by never letting it arrive.

## How it works

`main.py` (Python 3 standard library only, no network) writes the poem to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## Entry

- Competition: [A Poem for the Last Message You Never Sent](https://make.fun/c/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
- License: MIT
