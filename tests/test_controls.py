import pytest

from finance_ai_pack.rules.month_end_gating import can_proceed, evaluate


@pytest.mark.parametrize("status", ["UNKNOWN", "RED"])
def test_no_local_authority(tmp_path, status):
    file = tmp_path / "override.json"
    for data in ('{"approved":false}', '{"approved":true}', "[]", "broken"):
        file.write_text(data)
        assert not can_proceed(status, file)
    assert can_proceed("GREEN", file)


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), -float("inf")])
def test_nonfinite_holds(bad):
    assert evaluate(0, bad, [0]) == "RED"
    assert evaluate(0, 0, [0, bad]) == "RED"


def test_signed_amount_and_invalid_counts():
    assert evaluate(0, -1001, [0]) == "RED"
    assert evaluate(-1, 0, [0]) == "RED"
