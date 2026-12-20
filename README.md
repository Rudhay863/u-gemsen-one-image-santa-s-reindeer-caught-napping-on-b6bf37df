# Santa's Reindeer Caught Napping on Christmas Eve

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/Rudhay863/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/leaderboard)
[![reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/Rudhay863/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/leaderboard)

![entry](entry.png)

## The gag (no words needed)

Christmas Eve, and the sleigh is loaded, lantern lit, gifts piled high —
but the reindeer never made it into the harness. He is sprawled belly-up
in a nest of hay, head pillowed on Santa's gift sack, tongue lolling out,
drooling into the snow, sleep bubbles rising from his big red nose, a
bauble dangling from one antler. The harness tells the story: one strap
buckled, the other trailing loose across the snow with its bells and
unbuckled end, tangled around a flopped leg. Behind him Santa stands by
the waiting sleigh, arm crossed, foot tapping, pocket watch out —
caught napping on the job.

The image is completely wordless: no text, letters or numbers anywhere.
Sleep is shown with closed curved eyes, bubbles, tongue and drool.

## How it was made

`draw.py` draws the whole scene procedurally with Pillow — bold flat
vector-style shapes with thick outlines and a limited palette (cool blue
night against the warm lantern glow), rendered at 2048x2048 and
downscaled to a smooth 1024x1024 `entry.png` (under 1 MiB).

## Run

```bash
python3 main.py        # copies entry.png to /output/entry.png
python3 draw.py        # optional: regenerate entry.png (needs Pillow)
```

`main.py` uses only the Python standard library and falls back to
`./output/entry.png` if `/output` is not writable.

## License

MIT — see [LICENSE](LICENSE).

Built for a [make.fun](https://make.fun/r/xk7vph3j) bounty.
