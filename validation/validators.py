from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from exceptions import ValidationError


MAX_TEXT_LENGTH = 255
MAX_PRICE = Decimal("1000000000")
CENT = Decimal("0.01")


def _to_number(value, message):
    if isinstance(value, bool):
        raise ValidationError(message)

    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError, OverflowError):
        raise ValidationError(message) from None

    if not number.is_finite():
        raise ValidationError(message)

    return number


def validate_text(value, field="Value"):
    if not isinstance(value, str):
        raise ValidationError(f"{field} must be text.")

    text = value.strip()
    if not text:
        raise ValidationError(f"{field} cannot be empty.")

    if len(text) > MAX_TEXT_LENGTH:
        message = f"{field} cannot be longer than {MAX_TEXT_LENGTH}."
        raise ValidationError(message)
    
    return text


def validate_name(value, field="Name", min_length=1):
    if isinstance(min_length, bool) or not isinstance(min_length, int):
        raise ValidationError("Minimum length must be an integer.")

    if min_length < 1:
        raise ValidationError("Minimum length must be positive.")

    text = validate_text(value, field)

    if len(text) < min_length:
        raise ValidationError(
            f"{field} must have at least {min_length} characters."
        )

    return text

def validate_price(price):
    number = _to_number(price, "Price must be a number.")

    if number < 0:
        raise ValidationError("Price cannot be negative.")

    if number > MAX_PRICE:
        raise ValidationError(f"Price cannot be more than {MAX_PRICE:,}.")
    
    try:
        return number.quantize(CENT, rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ValidationError("Price cannot be represented correctly.") from None


def validate_discount(percent):
    number = _to_number(percent, "Discount must be a number.")

    if not 0 <= number <= 100:
        raise ValidationError("Discount must be between 0 and 100.")

    return number


def parse_id(value):
    if isinstance(value, bool):
        raise ValidationError("Please enter a valid id.")

    if isinstance(value, str):
        value = value.strip()

        if not value.isascii() or not value.isdecimal():
            raise ValidationError("Please enter a valid id.")

        try:
            value = int(value)
        except ValueError:
            raise ValidationError("Please enter a valid id.") from None

    elif not isinstance(value, int):
        raise ValidationError("Please enter a valid id.")

    if value < 1:
        raise ValidationError("Id must be a positive number.")

    return value