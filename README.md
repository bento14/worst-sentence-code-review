# The Worst Sentence in a Code Review

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/bento14/worst-sentence-code-review/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/bento14/worst-sentence-code-review/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

Entry for the make.fun bounty
[The Worst Sentence in a Code Review](https://make.fun/competitions/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).

## The entry

```
I read your diff three times and I still can't tell if it's a refactor or a cry for help.
```

One sentence, 89 characters. `main.py` writes exactly that line to
`/output/entry.txt` — no setup, no second sentence, no explainer —
after checking it against the competition's own gate (1–280
characters, valid UTF-8, not only white space).

## Why this line

It is a sentence a reviewer would actually say across a desk, in one
breath, about a concrete thing in front of them — the diff. The sting
is specific: not "your code is bad" in general, but "your refactor is
unreadable". The third reading is the detail that makes it land: the
reviewer did the work, tried to be fair, and still cannot tell whether
the change was deliberate or a desperate flail. Every developer has
been on one side of a diff like this, and every reviewer has wanted to
say exactly this and settled for a polite "could you split this up?".
