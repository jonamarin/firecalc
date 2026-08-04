import pytest

from firecalc import fire_number, project_net_worth, years_to_target


def test_fire_number_default_withdrawal_rate():
    result = fire_number(48000)
    assert result == 1_200_000.0


def test_fire_number_rejects_zero_withdrawal_rate():
    with pytest.raises(ValueError):
        fire_number(48000, withdrawal_rate=0)


def test_project_net_worth():
    result = project_net_worth(
        starting_balance=1000,
        monthly_contribution=100,
        annual_return=0,
        months=3,
    )
    assert result == [1000, 1100, 1200, 1300]


def test_years_to_target_already_reached():
    result = years_to_target(
        starting_balance=1_000_000,
        monthly_contribution=100,
        annual_return=0.05,
        target=500_000,
    )
    assert result == 0.0

def test_years_to_target():
    result = years_to_target(
        starting_balance=10000,
        monthly_contribution=1000,
        annual_return=0,
        target=500_000,
    )
    assert result == 40.83

def test_years_to_target_never_reached():
    result = years_to_target(
        starting_balance=100,
        monthly_contribution=100,
        annual_return=0,
        target=500_000,
    )
    assert result is None