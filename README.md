# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/WaterRainCat/restart-required-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/WaterRainCat/restart-required-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A [make.fun](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) entry for the **Restart Required to Update: The Honest One-Line Popup** bounty: a program whose whole job is to produce one brutally honest "Restart Required to Install Updates" popup line that interrupts someone mid-work.

## The line

> Restart required to install updates: your 40 unsaved tabs, the report due in an hour, and the password you never wrote down will all be gone in 60 seconds — and yes, we could have waited.

The setup is the popup everyone has met at the worst possible moment: 40 unsaved tabs, a report due in an hour, a password that exists only in your head. The turn is the honesty — the popup admits, out loud, that the restart did not have to happen now. It chose this minute anyway.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline so the file is exactly one line of 1–199 characters (187 characters).

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
