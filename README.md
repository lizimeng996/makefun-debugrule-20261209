# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) competition **The One-Sentence Debugging Rule**: one debugging rule, a single sentence of at most 200 characters, that names a real trap and hands over a concrete move.

## The rule

> A passing regression test can miss the bug; temporarily undo only the fix, confirm it fails for the original reason, then restore the fix and rerun.

**Character count: 148** (limit: 200)

The trap: a regression test that passes whether or not the fix is present, so it never actually guards the bug. The move: temporarily undo only the fix and confirm the test fails for the original reason before restoring the fix — a check you can run the same day, on the code in front of you.

## How it works

`main.py` validates the rule (one sentence, 1–200 characters, not whitespace only) and writes it to the absolute path `/output/entry.txt`:

```sh
python3 main.py
```

## Candidates

`candidates.md` lists the 18 candidate rules that were drafted and scored against the judge's brief, with the reasoning for why this one was picked and polished.
