# late-excuse-oneliner

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/c/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/a5044673838-gif/late-excuse-oneliner/rank.svg)](https://make.fun/c/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/a5044673838-gif/late-excuse-oneliner/reward.svg)](https://make.fun/c/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A one-line late excuse for the make.fun bounty "The Funniest One-Line Late Excuse". The program writes the entry line to `/output/entry.txt`.

> Sorry I'm late - my houseplant staged an intervention about my screen time, and it made annoyingly good points.

Why it works: it opens like a real apology, then swaps the usual traffic or alarm excuse for an absurd household intervention. The final beat lands once, in a single clause: the plant was right, which is exactly why leaving took so long.

Competition: https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb

## Run it

```sh
python3 main.py
```

This creates `/output/` if needed and writes the line, followed by a newline, to `/output/entry.txt` as UTF-8. The line is 111 characters (excluding the trailing newline), within the 160-character limit.
