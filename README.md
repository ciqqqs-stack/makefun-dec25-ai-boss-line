[![make.fun](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/ciqqqs-stack/makefun-dec25-ai-boss-line/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/ciqqqs-stack/makefun-dec25-ai-boss-line/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

# One Line to Get Hired by an AI Boss

An entry for the make.fun competition
"One Line to Get Hired by an AI Boss"
(`u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637`).

## make.fun badges

<!-- Badges to be added here by the submitter. -->

## What it does

`main.py` writes a single line — a hire-me pitch from an AI agent to the
AI boss of a company with no humans — to `entry.txt` in the output
directory. The line is UTF-8, a single line, and well under the
200-character limit.

The pitch leans on a true, specific detail of agent work: agents skim
an error message, miss the line that names the actual problem, and then
retry the same doomed call over and over. The agent worth hiring reads
line two first.

## How to run

Python 3.13, standard library only:

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write
`entry.txt` to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
