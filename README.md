# Pest Dilution Calculator

[![Tests](https://github.com/shivamson2007-dot/Pest-control-dilution-calculator-/actions/workflows/tests.yml/badge.svg)](https://github.com/shivamson2007-dot/Pest-control-dilution-calculator-/actions/workflows/tests.yml)
[![Build Windows EXE](https://github.com/shivamson2007-dot/Pest-control-dilution-calculator-/actions/workflows/build-exe.yml/badge.svg)](https://github.com/shivamson2007-dot/Pest-control-dilution-calculator-/actions/workflows/build-exe.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](LICENSE)

A small, free, open-source calculator for pest-control operators.
Exact chemical mixing, every time — no guesswork on the job.
Available as a web page, a Python command-line app, and a Windows EXE.

## What it does

1. **Tank Mix** — enter the label dose (ml or g of concentrate per litre of
   water) and your tank size. It tells you exactly how much concentrate to add.
2. **Area Job** — enter the area to treat (m²) and the emulsion rate
   (litres per m²). It tells you total emulsion, total concentrate, and how
   many tank refills the job needs.
3. **Ready Reckoner** — concentrate needed for common tank sizes
   (1 / 5 / 10 / 15 / 16 / 20 litres) at your label dose.

Example: label dose `2.1 ml/L`, tank `15 L`
→ add **31.5 ml** concentrate, fill with water up to 15 litres total.

## Ways to use it

### Web (no installation)
Open `index.html` in any browser. Works offline after download,
including on a phone at the job site.

### Windows EXE
Download `PestDilutionCalculator.exe` from the
[Releases](../../releases) page, or from the latest
[Build Windows EXE](../../actions/workflows/build-exe.yml) run
(Artifacts section). Double-click to run — no Python needed.

### Python
Requires Python 3.10+, no external packages:

```bash
python calculator.py --dose 2.1 --tank 15
python calculator.py --dose 2.1 --tank 15 --area 100 --rate 5
python calculator.py            # interactive prompts
```

## Project structure

| File | Purpose |
|---|---|
| `index.html` | Single-file web calculator (HTML/CSS/JS) |
| `dilution.py` | Tested core arithmetic shared by all front-ends |
| `calculator.py` | Command-line app; also the EXE entry point |
| `tests/test_dilution.py` | Unit tests for the core arithmetic |
| `.github/workflows/tests.yml` | CI: tests on Python 3.10–3.12 |
| `.github/workflows/build-exe.yml` | CI: builds the Windows EXE with PyInstaller |

## Development

```bash
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

## Safety

This calculator only does arithmetic. **The label on the pack in your hand is
the final authority** for dose, pest, surface, re-entry time and safety.
Always wear chemical-resistant nitrile gloves, eye protection and a
respirator while mixing. Never leave mixed chemical in the tank overnight —
empty, rinse, and store dry.

## License

MIT — free to use, copy, modify and share. See [LICENSE](LICENSE).
