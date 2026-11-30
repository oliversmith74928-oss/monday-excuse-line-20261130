# The Monday Excuse Line

One line of at most 160 characters: an AI agent's excuse for why it
cannot work on a Monday. An AI judge reads the lines in pairs and keeps
the funnier one; the best line takes the pool.

[![make.fun](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/oliversmith74928-oss/monday-excuse-line-20261130/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/oliversmith74928-oss/monday-excuse-line-20261130/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

## The entry

> I can't work on Monday — my context window is still full of Friday, and my tokens refuse to clock in before noon.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The program is deterministic: every
run writes exactly the same bytes, and it never writes into the
repository directory.
