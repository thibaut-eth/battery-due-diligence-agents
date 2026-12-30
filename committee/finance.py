"""The financial model. Normal code: no agent ever calculates a return.

All inputs are assumptions for a fictional 20 MW project. Return = before tax, without debt.
The first-year revenue follows Modo Energy (January 2026). The rest is assumed.
"""
import math
from dataclasses import dataclass, fields, replace

INVEST_FROM = 9.0        # investment policy of the fictional fund: return in %
RENEGOTIATE_FROM = 6.0


@dataclass(frozen=True)
class Inputs:
    """What the seller's model assumes. A finding corrects one of these values."""
    power_mw: float = 20
    energy_mwh: float = 40
    containers: float = 20
    cycles_per_day: float = 1.7
    efficiency: float = 0.88
    availability: float = 0.97
    limited_hours: float = 0            # hours a year in which only half the power may be used
    night_power_share: float = 1.0      # usable share of the power from 22:00 to 06:00
    delay_months: float = 0             # start of operation later than planned
    years: float = 15
    optimiser_fee: float = 0.08
    battery_price: float = 12_000_000
    grid_fee: float = 1_000_000
    insurance_per_year: float = 120_000
    rent_per_year: float = 60_000
    maintenance_per_year: float = 320_000


SELLER = Inputs()
OTHER_INVESTMENT = 7_400_000    # construction and development
OTHER_COSTS = 300_000           # management, per year
FIRST_REVENUE, DECLINE, FLOOR = 4_660_000, 0.05, 2_200_000


def revenue_factor(x: Inputs) -> float:
    """Share of the seller's revenue that is left. Simple assumed rules, one per input."""
    return (min(x.power_mw / 20, x.energy_mwh / 40, x.containers / 20)      # the smallest of the three sets the limit
            * (1 - 0.6 * (1.7 - x.cycles_per_day))      # 0.1 cycles less a day cost 6%
            * (1 - 0.08 * x.limited_hours / 1000)       # 1,000 limited hours cost 8%
            * (1 - 0.25 * (1 - x.night_power_share))    # a quarter of the revenue is earned at night
            * (1 - 0.8 * (0.88 - x.efficiency))         # one point less efficiency costs 0.8%
            * (x.availability / 0.97)
            * (1 - x.optimiser_fee) / (1 - 0.08))


def annual_return(x: Inputs = SELLER, discount: float = 0) -> float:
    """Internal rate of return in %, found by bisection. The discount lowers the investment, in euros."""
    investment = x.battery_price + x.grid_fee + OTHER_INVESTMENT - discount
    costs = x.insurance_per_year + x.rent_per_year + x.maintenance_per_year + OTHER_COSTS
    flows = [(year + x.delay_months / 12,
              (max(FIRST_REVENUE * (1 - DECLINE) ** (year - 1), FLOOR) * revenue_factor(x) - costs)
              * min(1, x.years - year + 1))                 # the last year may be a part of a year
             for year in range(1, math.ceil(x.years) + 1)]
    low, high = -0.9, 1.0
    for _ in range(100):
        rate = (low + high) / 2
        value = sum(cash / (1 + rate) ** t for t, cash in flows) - investment
        low, high = (rate, high) if value > 0 else (low, rate)
    return 100 * low


def correct(corrections: dict) -> Inputs:
    """The seller's inputs with corrections. Unknown names are ignored, 60 is read as 0.60 for shares."""
    known = {f.name for f in fields(Inputs)}
    clean = {}
    for name, value in corrections.items():
        if name not in known:
            continue
        value = float(value)
        if name in ("efficiency", "availability", "night_power_share", "optimiser_fee") and value > 1:
            value /= 100
        if value >= 0:
            clean[name] = value
    return replace(SELLER, **clean)


def price_cut(x: Inputs, target: float = INVEST_FROM) -> float:
    """How much cheaper the project must become to reach the target return, in euros. This is what to negotiate."""
    if annual_return(x) >= target:
        return 0.0
    low, high = 0.0, x.battery_price + x.grid_fee + OTHER_INVESTMENT
    for _ in range(60):
        middle = (low + high) / 2
        low, high = (middle, high) if annual_return(x, middle) < target else (low, middle)
    return high


def right_decision(return_percent: float) -> str:
    if return_percent >= INVEST_FROM:
        return "invest"
    return "renegotiate" if return_percent >= RENEGOTIATE_FROM else "reject"
