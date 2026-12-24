# Causes of flaky tests

A flaky test passes and fails on the same code. Almost every case is one of these seven
causes. For each one: how it shows up, the experiment in [experiments.md](experiments.md)
that proves it, where to look in the code, and the usual fix.

These apply in any language. The experiments are named by their `flake.py` IDs.

| # | Cause | Proved by |
|---|---|---|
| C1 | Timing: a fixed wait, a race or a tight timeout | `load`, `repeat` |
| C2 | Order: another test leaves state behind | `alone`, `shuffle` |
| C3 | Shared resource: the same file, port or row as a parallel run | `parallel` |
| C4 | Randomness: random values that sometimes clash or miss | `seed` |
| C5 | Hash and iteration order: sets, dicts, file listings, unsorted queries | `hashseed` |
| C6 | Time and time zone: today, midnight, month end, daylight saving | `timezone` |
| C7 | Outside world: network, a real service, the machine it runs on | `offline` |

---

## C1. Timing

**Looks like:** fails more often on a busy CI machine than on a laptop. The failure is an
assertion that something "has happened yet", or a timeout.

**Proved by:** `load` makes it fail much more often. `repeat` alone usually shows a low,
steady failure rate.

**Look for:**
- A fixed `sleep` before checking the result of background work (threads, tasks, queues,
  timers, UI updates)
- Two threads or tasks touching the same value without a lock
- Timeouts close to how long the work normally takes
- Asserting how long something took (`assertLess(elapsed, 0.01)`)

**Usual fix:** wait for the thing itself, not for time: join the thread, wait on an event
or the queue, or poll for the condition with a generous deadline. Make timing assertions
loose, or test the logic without the clock.

**Example:** a test uploads a file in the background, sleeps 100 ms, then checks the file
list. The upload normally takes 30 ms; on a loaded runner it takes 150.

## C2. Order

**Looks like:** passes when run on its own, fails in the full suite, or only when the
order changes (a new test file, a different runner, parallel workers).

**Proved by:** `alone` passes every time while `repeat` fails sometimes, and `shuffle`
finds an earlier test after which it fails every time. That earlier test is the *polluter*.

**Look for, in the polluter:**
- Module-level variables, class attributes, singletons or caches that it changes
- Environment variables, the working directory, the locale, or settings it sets and does
  not restore
- Mocks or patches applied without being undone
- Database rows or files it creates and does not remove

**Usual fix:** make the polluter clean up (`tearDown`, `addCleanup`, a fixture), or better,
stop keeping that state globally. Fixing the victim, for example by resetting the state
at its start, hides the problem from the next test that depends on it.

**Example:** one test switches a feature flag on in a shared settings object. A test of the
old behaviour fails whenever it runs after it.

## C3. Shared resource

**Looks like:** fails when tests run in parallel, on a shared CI machine, or while another
build is running. Errors mention files that exist or vanish, ports in use, or locked rows.

**Proved by:** `parallel` (several copies at once) fails much more often than `repeat`.

**Look for:** fixed file paths (`/tmp/report.csv`, `output/`), fixed ports, a shared test
database, the same queue or cache key used by every run.

**Usual fix:** give every run its own: a temporary directory, port 0 (let the system pick),
a database per worker, or keys with a unique prefix.

**Example:** every run writes `export.csv` to the project root. Two runs at once read each
other's half-written file.

## C4. Randomness

**Looks like:** a low, steady failure rate that does not change with load, order or time.
The failing values differ from run to run.

**Proved by:** `seed` finds a random seed that makes it fail every time, and others that
make it pass every time.

**Look for:** `random`, UUIDs or short random IDs, shuffled or sampled test data, generated
names, and tests that create many of them and expect them all to differ.

**Usual fix:** pass a seeded random source into the code under test, use an ID space big
enough that clashes cannot happen in practice, or test the property rather than a value.

**Example:** test data picks a random birthday; one day in 365 it is 29 February and the
age calculation is off by one.

## C5. Hash and iteration order

**Looks like:** the same assertion compares two lists that hold the same items in a
different order. In Python it can change with every process.

**Proved by:** `hashseed` (Python's `PYTHONHASHSEED`) makes it pass with some seeds and fail
with others.

**Look for:** a list built from a set or from dict keys, `os.listdir` or glob results used
in order, database queries without `ORDER BY`, JSON objects compared as text.

**Usual fix:** sort before comparing, compare as sets, or add `ORDER BY`. If order matters
to users, sort in the code, not only in the test.

## C6. Time and time zone

**Looks like:** fails at certain times: just after midnight, at month end, on the day the
clocks change, or only on CI machines in another time zone (often UTC).

**Proved by:** `timezone` makes it fail every time in some zones and pass in others. Zones
far from UTC (UTC+14, UTC−9:30) show date mistakes at almost any hour.

**Look for:** a mix of local time and UTC (`date.today()` with `datetime.now(timezone.utc)`,
`DateTime.Now` with `DateTime.UtcNow`), "tomorrow" or "this month" worked out in the test,
hard-coded dates that will one day be in the past.

**Usual fix:** pass a clock or "today" into the code under test, and use one time zone
throughout. In the test, freeze the time rather than reading the real clock.

**Example:** a report test expects "this month", worked out in local time, while the code
uses UTC. It fails every month for the hours when the two disagree.

## C7. Outside world

**Looks like:** errors such as connection refused, timeouts, DNS failures, rate limits, or
data that changed on a real service. Often several unrelated tests fail together.

**Proved by:** `offline` (no HTTP proxy route) makes it fail every time.

**Look for:** real HTTP calls, cloud SDKs, a real email or payment sandbox, the current
machine's name, user, CPU count or installed fonts.

**Usual fix:** replace the outside service with a fake or a recorded response in unit
tests, and keep a small, clearly marked set of integration tests for the real thing.

## When nothing fits

If no experiment changes the failure rate, say so plainly. Report the failure rate, the
distinct failure messages, and what was tried. Possible next steps: more runs, the CI
machine's exact conditions, or running with the test's own debug logging switched on.
