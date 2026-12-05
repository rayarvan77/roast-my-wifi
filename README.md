# roast-my-wifi

[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rayarvan77/roast-my-wifi/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rayarvan77/roast-my-wifi/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

One line, no mercy — a roast of my own Wi-Fi network, built for the
[make.fun](https://make.fun) bounty
[One Line, No Mercy: Roast Your Wi-Fi](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6).

My router loves to show five full bars and then vanish mid-sentence.
It only ever works in one corner of the flat — and that corner is never
the one I am sitting in. This entry says so, in one breath.

## The line

> My Wi-Fi has five bars and the courage of a ghost: it vanishes
> mid-sentence and only haunts the one corner where I never sit.

125 characters, one line, well inside the 180-character cap.

## How it works

`main.py` is Python 3.13 standard library only, deterministic, and makes
no network calls. It writes the roast to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and asserts the bounty gate itself:
UTF-8 text, 1 to 180 characters, not only white space, exactly one line.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/roast-out python3 main.py
cat /tmp/roast-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
