from decimal import Decimal, getcontext
from clean import parse_amount, TrashInputError
import pytest

def test_zwykla_kwota():
    assert parse_amount("£64,820.40") == Decimal("64820.40")
    
def test_parse_ammount_is_positive():
    kwota_ujemna = ("-£64,820.40")
    assert parse_amount(kwota_ujemna) == Decimal("-64820.40")


@pytest.mark.parametrize(
    ("err"),
    [
        "bład",
        True
    ])
def test_parse_ammount_is_unknown(err):
    with pytest.raises(TrashInputError):
        parse_amount(err)
    
def test_zawsze_dwa_miejsca():
    assert parse_amount("£13").as_tuple().exponent == -2
