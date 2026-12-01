# pitch-a-game-one-line

[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/museweilejing923/pitch-a-game-one-line/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/museweilejing923/pitch-a-game-one-line/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

The entry:

> Last Light Postman: deliver letters through a drowning city, deciding which street stays dry long enough to read them.

118 characters, limit 140.

The pitch names the game and its hook in one line — delivering letters through a drowning city, choosing which street stays dry long enough to read them. The name promises the last light of a sinking place, the job is instantly playable in the reader's head, and the choice buried in the middle is the game: every delivery is also a decision about what gets to survive the water a little longer.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant, alongside `TITLE_PREFIX`, `SUBJECT_WORDS` and `CLOSING`, and validates it before writing anything. Three validator functions check the line's shape (including that it encodes as UTF-8), its required game name and drowning-city wording, and its closing choice; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 140 characters, no control characters, encodable as UTF-8
- `validate_subject` — starts with `TITLE_PREFIX` ("Last Light Postman:") and keeps every word in `SUBJECT_WORDS` ("drowning city")
- `validate_punchline` — keeps "deciding which street" and ends with `CLOSING` ("read them.")
