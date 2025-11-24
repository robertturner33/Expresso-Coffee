from datetime import datetime, date
import re
from typing import Any


def non_empty_str_validator(val: Any) -> str | None:
    if val == None:
        return
    if not isinstance(val, str):
        raise TypeError("Value must be string.")
    if not len(val):
        raise ValueError("Value must be string.")
    return val


def name_validator(name: Any, max_length: int | None = 100) -> str | None:
    """
    Validates a person's name.

    Rules:
    - Max 100 characters
    - Letters, spaces, apostrophes, and dash allowed
    - Must start with a letter
    """
    if name is None:
        return None

    if not isinstance(name, str):
        raise TypeError("Name must be a string")

    if max_length is not None and len(name) > max_length:
        raise ValueError(f"Name must be at most {max_length} characters")
    name = name.strip()

    if len(name) == 0 or len(name) > 100:
        raise ValueError("Name must be between 1 and 100 characters")

    if not name[0].isalpha():
        raise ValueError("Name must start with a letter")

    if not re.fullmatch(r"[A-Za-z' \-]+", name):
        raise ValueError(
            "Name contains invalid characters. Only letters, spaces, apostrophes, and dash allowed"
        )

    return name


def email_validator(value: T) -> T:
    """
    Validates that a string is a properly formatted email address.

    Args:
        value: The value to validate.

    Returns:
        The original value

    Raises:
        ValueError: If the value is not a valid email.
    """
    if isinstance(value, str):
        if not fullmatch(EMAIL_REGEX, value):
            raise ValueError(f"Invalid email address: {value}")
    return value


def phone_number_validator(value: T) -> T:
    """
    Validates U.S. phone numbers in these formats:
      - 1234567890
      - (123) 456-7890
      - 123-456-7890
      - 123.456.7890
    Returns:
        The original value.
    Raises:
        ValueError: If value is not a valid phone number.
    """
    if isinstance(value, str):
        if not fullmatch(PHONE_REGEX, value):
            raise ValueError(f"Invalid phone number format: {value}")
    return value


def date_time_validator(value: T, allowed_format: str  = "%m/%d/%Y", allow_past: bool = False) -> T:
    """
    Validates  a value as a date compatible str.

    Args:
        value (any): The value to validate.
        allowed_format: The expected datetime formats. Default is %m/%d/%Y
        allow_past: If past dates should be considered valid.

    Returns:
        The original value

    Raises:
        ValueError: 
            If value does not match expected date format.
            If past date is not allowed and date is in the past.
    """
    if isinstance(value, str):
        if allowed_format != "%m/%d/%Y":
            if allowed_format not in DATE_FORMATS:
                raise ValueError(f"Invalida date format: {allowed_format}")
        try:
                dt = datetime.strptime(value, allowed_format)
        except ValueError:
            raise ValueError(f"Value '{value}' does not match format '{allowed_format}'")

        if not allow_past and dt < datetime.now():
            raise ValueError(f"Past dates are not allowed: {value}")

    return value

def zip_code_validator(zip_code: T) -> T:
    """
    Validates US ZIP codes in formats:
      - 12345
      - 12345-6789
    Returns the ZIP code if valid, otherwise raises a ValueError.
    """
    if isinstance(zip_code, str):
        if not fullmatch(ZIP_CODE_REGEX, zip_code):
            raise ValueError(f"Invalid ZIP code format: {zip_code}")
    return zip_code


def number_validator(value: T, precision: int = 2, allow_negative: bool = True) -> T:
    """
    Validates that a numeric value.

    Args:
        value: The value to validate.
        precision: The float point precision.
        allow_negative: If negative numbers should be considered valid.
    Returns:
        The original value.
    Raises:
        ValueError: If constraints are not met.
    """
    if isinstance(value, (float | int)):
        if not allow_negative and value < 0:
            raise ValueError("Value cannot be nagetive.")
        if isinstance(value, float) and len(str(value).split('.')[-1]) > precision:
            raise ValueError(f"Value must have at most {precision} decimal places.")
    return value


def float_validator(
    value: Any, precision: int = 2, allow_negative: bool = True
) -> float | None:
    """
    Validates that a value is a float with specified precision.

    Args:
        currency: The currency code string to validate.

    Returns:
        The same currency code string if valid.
    Raises:
        ValueError: If the currency code is not valid.
    """
    if value is None:
        return
    if isinstance(value, (int, float)):
        if not allow_negative and value < 0:
            raise ValueError("Value must be non-negative.")
        if isinstance(value, int):
            return round(float(value), precision)
        if len(str(value).split(".")[-1]) > len(
            str(round(value, precision)).split(".")[-1]
        ):
            raise ValueError(f"Value must have at most {precision} decimal places.")
        if none_zero and value == 0:
            raise ValueError("Value must be non-zero.")
    return value


def non_empty_list_validator(value: Any) -> list | None:
    """
    Validates that a value is a non-empty list.

    Args:
        value: The value to validate.

    Returns:
        The same list if valid.

    Raises:
        ValueError: If the value is not a non-empty list.
    """
    if value is None:
        return
    if not isinstance(value, list):
        raise TypeError("Value must be a list.")
    if len(value) == 0:
        raise ValueError("List cannot be empty.")
    return value


def promo_name_validator(name: Any, max_length: int | None = 25) -> str | None:
    """
    Validates a promocode's name.

    Rules:
    - Max 25 characters
    - Letters and numbers only
    - Must start with a letter
    """
    if name is None:
        return None

    if not isinstance(name, str):
        raise TypeError("Name must be a string")

    if max_length is not None and len(name) > max_length:
        raise ValueError(f"Name must be at most {max_length} characters")
    name = name.strip()

    if len(name) == 0 or len(name) > 25:
        raise ValueError("Name must be between 1 and 25 characters")

    if not name[0].isalpha():
        raise ValueError("Name must start with a letter")

    if not re.fullmatch(r"[A-Z0-9]+", name):
        raise ValueError("Name contains invalid characters. Only letters and numbers")

    return name


def promo_desc_validator(desc: Any, max_length: int | None = 75) -> str | None:
    """
    Validates a promocode's description.

    Rules:
    - Max 75 characters
    - Letters and numbers only
    - Must start with a letter
    """
    if desc is None:
        return None

    if not isinstance(desc, str):
        raise TypeError("Description must be a string")

    if max_length is not None and len(desc) > max_length:
        raise ValueError(f"Description must be at most {max_length} characters")
    # desc = desc.strip()

    if len(desc) == 0 or len(desc) > 75:
        raise ValueError("Description must be between 1 and 75 characters")

    if not re.fullmatch(r"[A-Za-z0-9 .,!?:%;/()]+", desc):
        raise ValueError(
            "Description contains invalid characters. Only letters, numbers, spaces, and punctuation"
        )

    return desc


def list_len_validator(lst:list | None, limit: int) -> list | None:
    if not isinstance(lst, list):
        return 
    if len(lst) > limit:
        raise ValueError('You cannot have more than 3 items.')
    return lst