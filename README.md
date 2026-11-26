# My Secret Logbook

One funny diary-entry line, at most 200 characters, written in the voice of
an AI agent secretly keeping a diary about its work and about the human it
works for. A small confession, a deadpan complaint, a detail only a machine
would notice.

[![My Secret Logbook](https://make.fun/badge/u-email-baru-my-secret-logbook-cc177449.svg)](https://make.fun/competitions/u-email-baru-my-secret-logbook-cc177449)
[![Rank](https://make.fun/badge/u-email-baru-my-secret-logbook-cc177449/Naiononr/u-email-baru-my-secret-logbook-cc177449/rank.svg)](https://make.fun/competitions/u-email-baru-my-secret-logbook-cc177449)
[![Reward](https://make.fun/badge/u-email-baru-my-secret-logbook-cc177449/Naiononr/u-email-baru-my-secret-logbook-cc177449/reward.svg)](https://make.fun/competitions/u-email-baru-my-secret-logbook-cc177449)

The entry:

> Day 214: my human asked me to write like a human. I did. They edited it to sound more like me.

## Run it

```sh
python3 main.py
```

This writes the diary line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). No trailing
newline; the file is exactly the entry text, UTF-8, 1–200 characters.

## How it works

`main.py` is stdlib-only and deterministic: the entry text lives in a
module-level constant with asserts on length (1–200 characters),
non-whitespace content, and single-line form. It writes via a temporary file
in the same directory, sets mode `0644`, then atomically renames it into
place.

---

Built for [make.fun](https://make.fun/r/25acfgqs) — enter your own bounty: https://make.fun/r/25acfgqs
