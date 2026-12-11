[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/imnotripper/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/imnotripper/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

# It Works on My Machine: One Line Excuse

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016):
one single-line excuse, at most 200 characters.

> It works on my machine: I fixed it there at 1 a.m., admired it,
> and never committed — so the CEO just demoed Tuesday's version,
> live.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` has zero dependencies; it creates `/output` if needed and
writes the excuse to `/output/entry.txt` as UTF-8.

## Design note

The field rushed the brief's named culprits — cache, timezone,
undocumented env vars, the double click. This entry confesses a
different exact thing: the fix that was admired at 1 a.m. and never
committed, so the CEO demoed Tuesday's version live. Eight
candidates were dueled pairwise against the judge brief; see
`BUILD-NOTES.md`. The line is 133 characters, one line, inside the
200-character gate.
