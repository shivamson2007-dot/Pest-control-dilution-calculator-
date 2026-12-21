"""Core dilution arithmetic for the Pest Dilution Calculator.

Pure functions, no I/O, standard library only. The web page (index.html)
and the command-line app (calculator.py) both implement the same maths;
this module is the tested reference implementation.

Safety: this module only does arithmetic. The label on the pack in hand
is the final authority for dose, pest, surface and safety.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import ceil

__all__ = ["TankMix", "AreaJob", "tank_mix", "area_job", "ready_reckoner"]

RECKONER_TANKS_L = (1, 5, 10, 15, 16, 20)


def _require_non_negative(name: str, value: float) -> float:
    value = float(value)
    if value < 0:
        raise ValueError(f"{name} must not be negative (got {value})")
    return value


@dataclass(frozen=True)
class TankMix:
    """Result of mixing one tank."""

    dose_per_litre: float   # ml or g of concentrate per litre of water
    tank_litres: float
    concentrate: float      # ml or g to add
    water_litres: float     # approximate water to fill to tank volume


@dataclass(frozen=True)
class AreaJob:
    """Result of planning a whole area treatment."""

    emulsion_litres: float
    concentrate: float      # ml or g, total for the job
    tank_refills: int       # ceil(emulsion / tank size); 0 if tank unknown


def tank_mix(dose_per_litre: float, tank_litres: float) -> TankMix:
    """Concentrate needed for one tank at the label dose."""
    dose = _require_non_negative("dose_per_litre", dose_per_litre)
    tank = _require_non_negative("tank_litres", tank_litres)
    concentrate = dose * tank
    water = max(tank - concentrate / 1000.0, 0.0)
    return TankMix(dose, tank, concentrate, water)


def area_job(
    dose_per_litre: float,
    area_m2: float,
    rate_litres_per_m2: float,
    tank_litres: float = 0.0,
) -> AreaJob:
    """Total emulsion, concentrate and tank refills for an area job."""
    dose = _require_non_negative("dose_per_litre", dose_per_litre)
    area = _require_non_negative("area_m2", area_m2)
    rate = _require_non_negative("rate_litres_per_m2", rate_litres_per_m2)
    tank = _require_non_negative("tank_litres", tank_litres)
    emulsion = area * rate
    refills = ceil(emulsion / tank) if tank > 0 and emulsion > 0 else 0
    return AreaJob(emulsion, dose * emulsion, refills)


def ready_reckoner(dose_per_litre: float) -> list[TankMix]:
    """Tank mixes for the common tank sizes at the given label dose."""
    return [tank_mix(dose_per_litre, t) for t in RECKONER_TANKS_L]
