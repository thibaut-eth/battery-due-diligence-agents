"""The setup without AI: a fixed list of checks, written by someone who knows the usual contract sentences.

Each check looks for one number in a contract and compares it with the seller's model. It is a fair opponent as
long as contracts use the usual words, and it is blind as soon as they do not.
"""
import re
from datetime import datetime

from .agents import Result
from .finance import SELLER, annual_return, correct, right_decision

NUMBER = r"([\d,.]*\d)"
CHECKS = [   # title, contract, pattern, model input, sentence in the model
    ("Agreed power", "grid_contract", rf"power is {NUMBER} MW\b", "power_mw", "20 MW of power"),
    ("Limited hours", "grid_contract", rf"reduce the power to 50% for up to {NUMBER} hours", "limited_hours",
     "in every hour of the year"),
    ("Connection fee", "grid_contract", rf"connection fee is €{NUMBER}", "grid_fee", "Grid connection fee"),
    ("Usable energy", "supply_contract", rf"provides {NUMBER} MWh", "energy_mwh", "40 MWh of usable energy"),
    ("Battery price", "supply_contract", rf"battery system is €{NUMBER}", "battery_price", "| Battery system |"),
    ("Delivery", "supply_contract", r"arrive on the site by (\d+ \w+ \d{4})", "delay_months", "must be on the site by"),
    ("Availability", "supply_contract", rf"availability of {NUMBER}%", "availability", "Technical availability"),
    ("Cycles", "warranty", rf"up to {NUMBER} full charging cycles a day", "cycles_per_day", "full charging cycles a day"),
    ("Efficiency", "warranty", rf"round-trip efficiency is {NUMBER}%", "efficiency", "round-trip efficiency"),
    ("Premium", "insurance_offer", rf"premium is €{NUMBER}", "insurance_per_year", "| Insurance |"),
    ("Containers", "insurance_offer", rf"room for {NUMBER} containers", "containers", "20 containers"),
    ("Lease", "land_lease", rf"runs for {NUMBER} years", "years", "covers 15 years"),
    ("Rent", "land_lease", rf"rent is €{NUMBER}\.", "rent_per_year", "| Rent for the land |"),
    ("Optimiser's fee", "revenue_contract", rf"keeps {NUMBER}% of the revenue", "optimiser_fee", "Optimiser's fee"),
    ("Power at night", "site_plan", rf"plant to {NUMBER}% of its power", "night_power_share", "day and night"),
]
SHARES = {"availability", "efficiency", "optimiser_fee", "night_power_share"}


def _value(name: str, text: str, match) -> float:
    """The number in the unit of the model."""
    if name == "delay_months":
        date = datetime.strptime(match[1], "%d %B %Y")
        return max(0, (date.year - 2027) * 12 + date.month - 7)      # planned: 1 July 2027
    value = float(match[1].replace(",", ""))
    if name == "years":
        return min(15, value - 1)                                    # the first year is construction
    if text[match.end():].startswith(", including 19% VAT"):
        value = round(value / 1.19)
    return value / 100 if name in SHARES else value


def checklist(room) -> Result:
    findings, corrections = [], {}
    for title, doc, pattern, name, in_model in CHECKS:
        text = room.documents[doc]
        matches = list(re.finditer(pattern, text))
        if not matches:
            continue
        match = matches[-1]     # an amendment stands at the end and counts more than the original text
        value = _value(name, text, match)
        if abs(value - getattr(SELLER, name)) > 1e-9:
            findings.append({"title": title, "passages": [
                {"document": "financial_model", "quote": _sentence(room.documents["financial_model"], in_model)},
                {"document": doc, "quote": _sentence(text, match[0])}],
                "why": f"{value:g} instead of {getattr(SELLER, name):g}"})
            corrections[name] = value
    percent = annual_return(correct(corrections))
    return Result("checklist", findings, corrections=corrections, annual_return=percent, decision=right_decision(percent))


def _sentence(text: str, part: str) -> str:
    start = text.index(part)
    left = max(text.rfind("\n", 0, start), text.rfind(". ", 0, start) + 1) + 1
    right = min(i for i in (text.find("\n", start), text.find(". ", start) + 1 or len(text), len(text)) if i > 0)
    return text[left:right].strip()
