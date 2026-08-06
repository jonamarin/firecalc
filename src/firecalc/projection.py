def fire_number(annual_expenses: float, withdrawal_rate: float = 0.04) -> float:
    """Patrimonio objetivo para cubrir annual_expenses de por vida a withdrawal_rate."""
    if annual_expenses < 0:
        raise ValueError("annual_expenses must be non-negative")
    if withdrawal_rate <= 0:
        raise ValueError("withdrawal_rate must be positive")
    return annual_expenses / withdrawal_rate


def _monthly_rate(annual_return: float) -> float:
    return (1 + annual_return) ** (1 / 12) - 1


def project_net_worth(
    starting_balance: float,
    monthly_contribution: float,
    annual_return: float,
    months: int,
) -> list[float]:
    """Trayectoria mes a mes del patrimonio, incluyendo el mes 0 (starting_balance)."""
    if months < 0:
        raise ValueError("months must be non-negative")

    rate = _monthly_rate(annual_return)
    balances = [starting_balance]
    balance = starting_balance
    for _ in range(months):
        balance = balance * (1 + rate) + monthly_contribution
        balances.append(balance)
    return balances


def years_to_target(
    starting_balance: float,
    monthly_contribution: float,
    annual_return: float,
    target: float,
    max_years: int = 60,
) -> float | None:
    """Años (fraccionarios, redondeados a meses) para alcanzar target.

    None si nunca se alcanza dentro de max_years (p. ej. contribution <= 0
    y starting_balance ya está por debajo del target).
    """
    if starting_balance >= target:
        return 0.0

    rate = _monthly_rate(annual_return)
    balance = starting_balance
    for month in range(1, max_years * 12 + 1):
        balance = balance * (1 + rate) + monthly_contribution
        if balance >= target:
            return round(month / 12, 2)
    return None


def monthly_savings_needed(
    target: float, years: int, starting_balance: float, annual_return: float
) -> float:
    n = years * 12
    rate = _monthly_rate(annual_return)
    if rate == 0:
        return (target - starting_balance) / n
    return (target - starting_balance * (1 + rate) ** n) / (
        ((1 + rate) ** n - 1) / rate
    )