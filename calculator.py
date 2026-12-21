"""Pest Dilution Calculator - command-line app.

Run directly with Python, or as the packaged Windows EXE
(see .github/workflows/build-exe.yml).

Examples:
    python calculator.py --dose 2.1 --tank 15
    python calculator.py --dose 2.1 --tank 15 --area 100 --rate 5
    python calculator.py            # interactive prompts
"""

from __future__ import annotations

import argparse
import sys

from dilution import area_job, ready_reckoner, tank_mix


def _fmt(value: float) -> str:
    return f"{value:,.2f}".rstrip("0").rstrip(".")


def _ask(label: str, default: float) -> float:
    raw = input(f"{label} [{default}]: ").strip()
    return float(raw) if raw else default


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Exact pest-control chemical dilution: tank mix, area job, ready reckoner."
    )
    parser.add_argument("--dose", type=float, help="label dose, ml or g per litre of water")
    parser.add_argument("--tank", type=float, help="tank size in litres")
    parser.add_argument("--area", type=float, help="area to treat in square metres (optional)")
    parser.add_argument("--rate", type=float, default=5.0,
                        help="emulsion litres per square metre (default 5)")
    args = parser.parse_args(argv)

    try:
        dose = args.dose if args.dose is not None else _ask("Label dose (ml/L or g/L)", 2.1)
        tank = args.tank if args.tank is not None else _ask("Tank size (litres)", 15)
        mix = tank_mix(dose, tank)
    except (ValueError, EOFError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2

    print("\nTank mix")
    print(f"  Add {_fmt(mix.concentrate)} ml/g concentrate, "
          f"fill with water up to {_fmt(mix.tank_litres)} litres total.")

    if args.area is not None:
        job = area_job(dose, args.area, args.rate, tank)
        print("\nArea job")
        print(f"  Emulsion needed:    {_fmt(job.emulsion_litres)} litres")
        print(f"  Concentrate needed: {_fmt(job.concentrate)} ml/g")
        print(f"  Tank refills:       {job.tank_refills}")

    print("\nReady reckoner (concentrate per tank)")
    for row in ready_reckoner(dose):
        print(f"  {_fmt(row.tank_litres):>4} L tank -> {_fmt(row.concentrate)} ml/g")

    print("\nSafety: the label on the pack in hand is the final authority for dose.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
