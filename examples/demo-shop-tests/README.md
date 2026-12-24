# Demo: a shop with flaky tests

A small online shop with a cart, promo codes, orders, delivery dates and order emails,
and 15 tests. Most of the time all the tests pass. Sometimes some of them don't, and nothing in
the code changed.

Finding out which tests, and why, is Flake's job, so the answers are not written down
here.

## Running the tests

You need Python 3.9 or newer. Nothing to install.

```bash
cd examples/demo-shop-tests
python -m unittest discover -s tests
python -m shop          # try the shop itself
```

Run the tests a few times. You may need more than a few.

## Trying Flake on it

Once the skill exists (later this week), open this folder in your coding agent and run:

```text
/flake
```

Please don't fix the tests or the shop. They are meant to stay flaky.
