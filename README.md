# Out-of-Office One-Liner

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/imusic-487/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/imusic-487/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500) on make.fun.

`main.py` writes a single warm, human out-of-office auto-reply line to `/output/entry.txt`:

> Out of office, trading emails for sunshine — back Monday, slightly sunburned and much happier.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unavailable, it falls back to `output/entry.txt` next to the script. The line is written with no trailing newline.
