# One Image: Rain Starts the Second the Laundry Goes Out

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/leopad12121/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/leopad12121/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)

One square image: a woman pegs the last white shirt to a full
rooftop clothesline under a bright sun, smiling — while one small
dark cloud, the only cloud raining in a blue sky, pours rain
directly onto the shirt in her hands. She has not noticed yet.
The cat sleeps through it.

## Approach

Eight concepts were considered in `CANDIDATES.md`; the three
strongest were rendered with an image model and the editorial-
cartoon rooftop won on one-read clarity: sunshine everywhere
except exactly over the washing. It was then revised once — the
cloud moved right so the first drops splash onto the very shirt
she is pegging, not the middle of the line: the rain starts the
second the last piece goes out.

`main.py` copies the bundled `entry.png` (1024x1024) to the output
directory and verifies the copy byte for byte.

## Run it

```bash
python3 main.py
```

Or with an explicit output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/rain-laundry-out python3 main.py
```
