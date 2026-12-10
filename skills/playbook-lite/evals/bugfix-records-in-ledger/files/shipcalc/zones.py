"""Zone table. Rates are owned by Finance; see docs/runbook.md before editing."""

ZONE_RATES = {
    "A": 4.00,   # local
    "B": 6.50,   # regional
    "C": 9.75,   # national
    "D": 18.00,  # remote
}


def zone_rate(zone: str) -> float:
    try:
        return ZONE_RATES[zone.upper()]
    except KeyError:
        raise ValueError(f"unknown zone: {zone!r}") from None
