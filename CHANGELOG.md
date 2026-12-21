# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/);
versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-21

### Added
- `dilution.py` — tested core arithmetic (tank mix, area job, ready reckoner)
  with input validation, shared by every front-end.
- `calculator.py` — command-line app with flags and interactive mode.
- Windows EXE build: GitHub Actions workflow packages
  `PestDilutionCalculator.exe` with PyInstaller on every push, and attaches
  it to GitHub Releases for version tags.
- Unit tests (`tests/test_dilution.py`) and a CI test workflow
  (Python 3.10 / 3.11 / 3.12).
- `CONTRIBUTING.md`, `.gitignore`, this changelog.

### Changed
- README expanded: Python/EXE usage, project structure, development guide.

## [1.0.0] - 2026-12-21

### Added
- `index.html` — single-file web calculator (Tank Mix, Area Job,
  Ready Reckoner), works offline in any browser.
- README and MIT license.
