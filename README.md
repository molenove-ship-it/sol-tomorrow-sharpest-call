# SOL Tomorrow: The Sharpest Call Wins

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/molenove-ship-it/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/molenove-ship-it/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A one-or-two-sentence Solana (SOL) price call for tomorrow, with a market
thesis and an invalidation level — built for the make.fun bounty
**SOL Tomorrow: The Sharpest Call Wins**.

Referral: `h231977a`

## The call

> SOL closes tomorrow near $61.50, sliding from today's $64 after losing $68 support on heavy selling and falling open interest, with the $62.35 low giving way as momentum traders press shorts below the 50-day average. The call fails if SOL reclaims $70, the level it was rejected from on Dec 4.

## How it works

`main.py` is fully deterministic: no input, no network, no randomness.
It writes the fixed call to `/output/entry.txt` and refuses to write
anything that would fail the competition gate (UTF-8 text, 1–300
characters, not only whitespace).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
