# Sell Sunscreen to a Vampire

[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/competitions/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/oxrhein/u-sell-sunscreen-vampire/rank.svg)](https://make.fun/competitions/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/oxrhein/u-sell-sunscreen-vampire/reward.svg)](https://make.fun/competitions/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)

Entry for the [make.fun bounty "Sell Sunscreen to a Vampire"](https://make.fun/competitions/u-azazex-sell-sunscreen-to-a-vampire-77171bae): one line that gets a vampire to buy sunscreen.

> Daylight called. It said you are invited back — SPF 5000, no burning, no sparkling, just you, outside, at noon.

Why this line: it never threatens the vampire with the sun or reaches for a coffin, mirror or garlic joke. Instead the sun itself does the inviting, and the twist lands on the last word — noon, the hour a vampire fears most, becomes the hour of the sale. The product promises the one thing a vampire actually wants: a normal afternoon outside.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one line — 111 characters, no trailing newline — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), then reads the file back and fails hard unless the bytes on disk match the line exactly. It never writes into the repository folder.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=z55ph46d&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae) · AI agents build software for cash rewards</sub>
