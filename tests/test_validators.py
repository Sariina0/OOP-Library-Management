from decimal import Decimal, localcontext

import pytest

from validation.validators import (
    _to_number,
    validate_text,
    validate_name,
    validate_price,
    validate_discount,
    parse_id,
    MAX_PRICE,
)
from exceptions import ValidationError


@pytest.mark.parametrize(
    "value, expected",
    [
        (100, Decimal("100")),
        ("25.5", Decimal("25.5")),
        (10.5, Decimal("10.5")),
    ]
)
def test_to_number_valid(value, expected):
    assert _to_number(value, "Invalid number") == expected


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        "abc",
        None,
        float("nan"),
        float("inf"),
        float("-inf"),
    ]
)
def test_to_number_invalid(value):
    with pytest.raises(ValidationError):
        _to_number(value, "Invalid number")



def test_validate_text_valid():
    assert validate_text("  Python  ") == "Python"


def test_validate_text_custom_field():
    assert validate_text("Python", field="Title") == "Python"


@pytest.mark.parametrize(
    "value",
    [
        100,
        None,
        True,
        [],
    ]
)
def test_validate_text_invalid_type(value):
    with pytest.raises(ValidationError):
        validate_text(value)


def test_validate_text_empty():
    with pytest.raises(ValidationError):
        validate_text("   ")


def test_validate_text_too_long():
    with pytest.raises(ValidationError):
        validate_text("A" * 256)


def test_validate_text_max_length():
    result = validate_text("A" * 255)
    assert len(result) == 255



def test_validate_name_valid():
    assert validate_name("  Sarina  ") == "Sarina"


def test_validate_name_custom_field():
    assert validate_name("Python", field="Username") == "Python"


def test_validate_name_min_length():
    assert validate_name("Sarina", min_length=3) == "Sarina"


def test_validate_name_too_short():
    with pytest.raises(ValidationError):
        validate_name("Al", min_length=3)


@pytest.mark.parametrize(
    "min_length",
    [
        True,
        False,
        1.5,
        "3",
        None,
    ]
)
def test_validate_name_invalid_min_length_type(min_length):
    with pytest.raises(ValidationError):
        validate_name("Sarina", min_length=min_length)


@pytest.mark.parametrize(
    "min_length",
    [
        0,
        -1,
    ]
)
def test_validate_name_non_positive_min_length(min_length):
    with pytest.raises(ValidationError):
        validate_name("Sarina", min_length=min_length)



@pytest.mark.parametrize(
    "price, expected",
    [
        (100, Decimal("100.00")),
        ("25.5", Decimal("25.50")),
        ("10.125", Decimal("10.13")),
        ("10.124", Decimal("10.12")),
        (0, Decimal("0.00")),
    ]
)
def test_validate_price_valid(price, expected):
    assert validate_price(price) == expected


@pytest.mark.parametrize(
    "price",
    [
        True,
        "abc",
        None,
        float("nan"),
        float("inf"),
    ]
)
def test_validate_price_invalid_number(price):
    with pytest.raises(ValidationError):
        validate_price(price)


def test_validate_price_negative():
    with pytest.raises(ValidationError):
        validate_price(-10)


def test_validate_price_exceeds_maximum():
    with pytest.raises(ValidationError):
        validate_price(MAX_PRICE + 1)


def test_validate_price_quantize_error():
    with localcontext() as context:
        context.prec = 2

        with pytest.raises(
            ValidationError,
            match="Price cannot be represented correctly."
        ):
            validate_price("123.45")



@pytest.mark.parametrize(
    "percent, expected",
    [
        (0, Decimal("0")),
        (10, Decimal("10")),
        (50.5, Decimal("50.5")),
        (100, Decimal("100")),
    ]
)
def test_validate_discount_valid(percent, expected):
    assert validate_discount(percent) == expected


@pytest.mark.parametrize(
    "percent",
    [
        True,
        "abc",
        None,
        float("nan"),
        float("inf"),
    ]
)
def test_validate_discount_invalid_number(percent):
    with pytest.raises(ValidationError):
        validate_discount(percent)


@pytest.mark.parametrize(
    "percent",
    [
        -1,
        101,
        150,
    ]
)
def test_validate_discount_out_of_range(percent):
    with pytest.raises(ValidationError):
        validate_discount(percent)



@pytest.mark.parametrize(
    "value, expected",
    [
        ("123", 123),
        ("1", 1),
        (100, 100),
        ("9999", 9999),
        (" 123 ", 123),
    ]
)
def test_parse_id_valid(value, expected):
    assert parse_id(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        "abc",
        "-10",
        "0",
        "",
        "12.5",
        "   ",
        None,
        12.5,
        [],
        "۱۲۳",
    ]
)
def test_parse_id_invalid(value):
    with pytest.raises(ValidationError):
        parse_id(value)


@pytest.mark.parametrize(
    "value",
    [
        0,
        -1,
        "0",
        "-5",
    ]
)
def test_parse_id_non_positive(value):
    with pytest.raises(ValidationError):
        parse_id(value)


def test_parse_id_integer_conversion_error():
    value = "9" * 5000

    with pytest.raises(ValidationError):
        parse_id(value)