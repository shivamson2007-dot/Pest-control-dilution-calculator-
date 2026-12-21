# Contributing

Thanks for helping make exact mixing easy for every operator.

## Ground rules

- **Safety first.** Never hard-code a chemical dose as a recommendation.
  The label on the pack in hand is the final authority; the calculator
  only does arithmetic with the dose the user enters.
- Keep it dependency-free: Python standard library and plain HTML/CSS/JS.
- Every change to the arithmetic needs a test in `tests/test_dilution.py`.

## Development

```bash
python -m unittest discover -s tests -v   # run tests
python calculator.py --dose 2.1 --tank 15 # try the CLI
```

Open `index.html` in a browser for the web version. If you change the
maths, update `dilution.py`, `index.html` and the tests together so all
front-ends agree.

## Pull requests

Small, focused PRs with a clear description are easiest to review.
Add a line to `CHANGELOG.md` under "Unreleased" for user-visible changes.
