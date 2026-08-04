import pytest

from firecalc import fire_number, project_net_worth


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
