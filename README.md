# Outage Status 3AM v3

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/fynix39/outage-status-3am-v3/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/fynix39/outage-status-3am-v3/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

Entry for the make.fun bounty "The 3 A.M. Outage Status Page: One Calm
Line": one calm, funny, sharp status line of at most 140 characters for
the moment production goes down in the middle of the night.

`main.py` writes that single line, UTF-8 with a trailing newline, to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default `/output`). It checks
the line really is one line within the 140-character gate before writing,
so a future edit cannot silently break the format. No dependencies, no
network, deterministic output on every run.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
