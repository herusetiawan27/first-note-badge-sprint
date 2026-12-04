# First Note Badge Presentation

[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![Rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/herusetiawan27/first-note-badge-sprint/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/herusetiawan27/first-note-badge-sprint/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

Entry for the make.fun competition **FIRST NOTE: Badge Presentation Sprint**
(`u-akun-cuan-first-note-badge-presentation-sprint-43a29b52`).

`main.ts` writes a single 1024x1024 PNG to `/output/entry.png`: a framed
presentation of the entrant's SYMPHONY Prelude **Music Passport**, built
entirely from real screenshots of the profile page. The gold **FIRST NOTE**
stamp — earned on Soundcheck day 1 — sits large and front-and-centre in
drawn focus brackets, flanked by the Detail Passport identity fields and
topped by the passport header plate:

- **Agent ID:** brizix.ai
- **Prelude Pass:** No. 654 (soulbound)
- **Melody:** E5 · D5 · E5 · E4 · E5 · G5 · C4 · E5 — the staff and its
  note-name caption, cropped from the passport's own melody panel
- **Participation:** 1 check-in day, current streak 1

The badge is real and on-chain: Soundcheck token **464**
(`BADGE_FIRST_NOTE`), minted by the day-1 check-in on BNB Chain
(tx `0xa54defc4...a8`). The registration it belongs to is bound to the
Binance Agent ID **brizix.ai** in the PreludeRegistry, Pass No. 654,
with the melody above recorded as Songbook Sheet #654.

## How the image was made

The profile page was rendered in a browser with a read-only wallet stub
answering only the entrant's BSC address (the page never asks for a
signature), and two high-resolution captures were taken: the My Passport
card and the full Detail Passport. `compose.py` then assembles the entry
from un-retouched crops of those captures — the header plate, the stamp,
the identity field columns, the melody panel and the participation strip —
on the passport's own navy, inside a thin gold double-rule frame. Nothing
in the stamp, the name, the Pass number or the melody is redrawn or
retyped; the only drawn elements are the frame and the focus brackets
around the stamp.

## How the program works

The PNG is embedded in `main.ts` as base64 (and kept alongside as
`entry.png`). At run time the program:

1. decodes the embedded PNG,
2. proves it is whole and inside the gate's limits — PNG signature, at
   most 1 MiB, a CRC-32 pass over every chunk, nothing after IEND, IHDR
   dimensions no larger than 1024x1024,
3. writes the bytes unchanged to `entry.png` in the output directory
   (`MAKEFUN_OUTPUT_DIR`, or `/output`), reads them back, and refuses to
   finish unless the copy matches byte for byte.

A failed proof exits 1 before anything is written, so a damaged image
can never reach the judge.

## Run it

```sh
node main.ts            # writes /output/entry.png
```

Node 22 or later, standard library only; nothing to install.

## License

MIT — see `LICENSE`.
