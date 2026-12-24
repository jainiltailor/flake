# Experiments

How `flake.py` tests each cause in [causes.md](causes.md). Every experiment runs the same
test many times with one condition changed, and compares the failure rate with the normal
run (the *baseline*).

## The test command

Flake needs a command that runs the flaky test and exits with 0 when it passes. For
Python it can build one from a test ID:

| Runner | Test ID | Command Flake builds |
|---|---|---|
| unittest | `tests.test_x.Case.test_y` | `python -m unittest tests.test_x.Case.test_y` |
| pytest | `tests/test_x.py::test_y` | `python -m pytest -q -p no:cacheprovider tests/test_x.py::test_y` |

For any other language, pass the command yourself with `--cmd`, for example
`--cmd "npx jest -t 'adds items'"` or `--cmd "dotnet test --filter Name~AddsItems"`. The
experiments that need to know about Python (`shuffle`, `seed`, `hashseed`) are skipped for
custom commands; the others work for any language.

## The experiments

| ID | Changes | Runs | Shows |
|---|---|---|---|
| `repeat` | Nothing | 30 by default | The baseline failure rate and the distinct failure messages |
| `alone` | Runs only this test, not the suite | 30 | C2 if it never fails alone but does in the suite |
| `shuffle` | Runs the suite in a random order, each with a recorded seed | 20 orders | C2: the order that fails, then the single earlier test that causes it |
| `parallel` | Runs 4 copies at the same time, in the same folder | 10 rounds | C3 if it fails much more often |
| `load` | Keeps every CPU core busy with other processes | 30 | C1 if it fails much more often |
| `seed` | Fixes Python's random seed to 0, 1, 2 and so on | 50 seeds | C4: a seed that fails every time |
| `hashseed` | Sets `PYTHONHASHSEED` to 0, 1, 2 and so on | 30 seeds | C5: hash seeds that fail and ones that pass |
| `timezone` | Sets `TZ` to UTC, Pacific/Kiritimati (UTC+14), Pacific/Marquesas (UTC−9:30) and America/St_Johns (UTC−3:30) | 5 each | C6: a zone where it fails every time |
| `offline` | Points HTTP and HTTPS at an address that refuses connections | 5 | C7 if it fails every time |

Notes:

- `seed` works by adding a small `sitecustomize.py` to the test's Python path that calls
  `random.seed(...)` at start-up. It does not change any project file.
- `timezone` works on Linux and macOS. On Windows, Python does not read `TZ` with zone
  names, so run it in WSL or on CI.
- `offline` blocks most HTTP clients through their proxy settings. It does not block raw
  sockets, so a test that still passes offline might still use the network.
- `parallel` and `load` need several CPU cores to mean much. Flake says when it ran on one.

## Reading the results

Write the baseline rate as `failed/runs`, never as a percentage alone: "3/30" is honest
about how little 30 runs can show.

An experiment counts as **evidence** when one of these holds:

1. **It makes the test fail almost every time:** at least 9 of 10 runs under the condition,
   for example one shuffle seed, one random seed, or one time zone.
2. **It removes the failures:** 0 failures in enough runs that, at the baseline rate, at
   least one failure would have been expected with 95% certainty. With a baseline of
   `f/n`, that needs about `3n/f` runs.
3. **It changes the rate a lot:** at least 3 times the baseline rate, with at least 5
   failures, for `load` and `parallel`.

The verdict uses the strongest evidence found:

| Verdict | Meaning |
|---|---|
| PROVEN | A condition you can name makes it fail at least 9 times in 10, and a command reproduces it |
| LIKELY | One experiment changed the rate a lot (rule 2 or 3), but nothing makes it fail every time |
| NOT FOUND | No experiment changed the rate. Report what was tried |
| NOT FLAKY | No failures in the baseline, so there was nothing to explain. Suggest more runs |

## Finding the polluter

When a shuffled order fails, Flake looks for the one earlier test that causes it: it runs
each test that came before, paired with the flaky test (`earlier, flaky`), and keeps the
pairs that fail. If one pair fails every time, that earlier test is the polluter, and
`earlier, flaky` is the reproduce command. If no single test does it, it reports the
shortest failing order it found.

## The reproduce command

Every PROVEN verdict comes with one command that fails at least 9 times in 10, for
example:

```bash
PYTHONHASHSEED=7 python -m unittest tests.test_x.Case.test_y
TZ=Pacific/Kiritimati python -m unittest tests.test_x.Case.test_y
python -m unittest tests.test_a.Case.test_polluter tests.test_x.Case.test_y
```

It is the proof. A fix is only done when this command passes 10 times in 10, and the
`repeat` baseline shows no failures in enough runs (rule 2).

## Failure messages

Flake groups failures by their message, with numbers, memory addresses and temporary
paths replaced by placeholders, so `AssertionError: 29 != 30` and `AssertionError: 28 != 30`
count as one kind. Two or more kinds of failure in one test usually means two causes: look
at each separately.
