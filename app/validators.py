from collections.abc import Callable
from datetime import datetime, date
import re
from re import fullmatch, compile, match
from typing import Any, TypeVar

T = TypeVar("T")

PHONE_REGEX = compile(
    r"^("
    r"\d{10}"
    r"|\(\d{3}\)\s\d{3}-\d{4}"
    r"|\d{3}-\d{3}-\d{4}"
    r"|\d{3}\.\d{3}\.\d{4}"
    r")$"
)
NAME_REGEX = compile(r"^[A-Za-z](?:[A-Za-z\s'-]*[A-Za-z])?$")
EMAIL_REGEX = compile(r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]+$)")
ZIP_CODE_REGEX = compile(r"^\d{5}(-\d{4})?$")
DATE_FORMATS = {
    "%Y-%m-%d",
    "%m/%d/%Y",
    "%d/%m/%Y",
    "%m-%d-%Y",
    "%d-%m-%Y",
    "%B %d, %Y",
    "%b %d, %Y",
    "%d %B %Y",
    "%Y/%m/%d",
    "%Y.%m.%d",
    "%Y%m%d",
    "%Y-%m-%d %H:%M:%S",
    "%d/%m/%Y %H:%M",
    "%Y-%m-%dT%H:%M:%S%z",
}

DATE_FORMAT_DESCRIPTIONS = {
    "%Y-%m-%d": "YYYY-MM-DD",
    "%m/%d/%Y": "MM/DD/YYYY",
    "%d/%m/%Y": "DD/MM/YYYY",
    "%m-%d-%Y": "MM-DD-YYYY",
    "%d-%m-%Y": "DD-MM-YYYY",
    "%B %d, %Y": "Month DD, YYYY (e.g., January 01, 2025)",
    "%b %d, %Y": "Mon DD, YYYY (e.g., Jan 01, 2025)",
    "%d %B %Y": "DD Month YYYY (e.g., 01 January 2025)",
    "%Y/%m/%d": "YYYY/MM/DD",
    "%Y.%m.%d": "YYYY.MM.DD",
    "%Y%m%d": "YYYYMMDD",
    "%Y-%m-%d %H:%M:%S": "YYYY-MM-DD HH:MM:SS",
    "%d/%m/%Y %H:%M": "DD/MM/YYYY HH:MM",
    "%Y-%m-%dT%H:%M:%S%z": "YYYY-MM-DDTHH:MM:SS+ZZZZ (ISO 8601)",
}

PATTERN_DESCRIPTIONS = {
    r"^[A-Z][A-Z0-9]*$": "uppercase letters and numbers, must start with a letter",
    r"^[A-Za-z0-9 .,!?:%;/()$]+$": "letters, numbers, spaces, and common punctuation (.,!?:%;/()$)",
    r"^[A-Za-z](?:[A-Za-z\s'-]*[A-Za-z])?$": "letters, spaces, apostrophes, and hyphens, must start and end with a letter",
    r"^[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}$": "16 alphanumeric characters in format XXXX-XXXX-XXXX-XXXX",
}


def regex_validator(value: T, pattern: str, error_msg: str | None = None) -> T:
    """
    Validates that a value matches a given regex pattern.

    Args:
        value: The value to validate.
        pattern: The regex pattern to match against.
        error_msg: The error message to raise if validation fails. Optional.

    Returns:
        The original value.
    Raises:
        ValueError: If the value does not match the pattern.
    """
    if isinstance(value, str):
        if not fullmatch(pattern, value):
            if error_msg:
                raise ValueError(error_msg)
            else:
                # Try to get a friendly description, fallback to pattern
                friendly_desc = PATTERN_DESCRIPTIONS.get(pattern)
                if friendly_desc:
                    raise ValueError(f"Value must contain only {friendly_desc}")
                else:
                    raise ValueError(
                        f"Value does not match the required pattern: {pattern}"
                    )
    return value


def length_validator(
    value: T, min_len: int | None = None, max_len: int | None = None
) -> T:
    """Validates that the length of a value is within the specified bounds.

    The function supports strings, lists, tuples, and integers. For integers, the length
    is calculated as the number of digits in the absolute value (negative sign is ignored).

    Args:
        value (Any): The value to validate.
        min_len (int | None, optional): Minimum allowed length. Must be at least 1 if provided.
        max_len (int | None, optional): Maximum allowed length. Must be at least 1 if provided.

    Raises:
        ValueError: If both `min_len` and `max_len` are None.
        ValueError: If `value` type does not have __len__ attribute. See notes for int type.
        ValueError: If the value's length is less than `min_len`.
        ValueError: If the value's length exceeds `max_len`.

    Returns:
        Any: The original value.

    Notes:
        - For integers, the string representation of the absolute calue is used to get length.
    """
    if value is not None:
        if not (min_len or max_len):
            raise ValueError(
                "Must provide at least one argument for 'min_len' or 'max_len'."
            )

        if isinstance(value, int):
            value = str(abs(value))  # type: ignore
        try:
            _length = len(value)  # type: ignore
        except TypeError:
            raise ValueError(f"Value of type {type(value)} is not supported.")

        def custom_message(limit, limit_type):
            if limit_type == "min":
                if isinstance(value, str):
                    msg = "Value does not meet minimum required length of"
                else:
                    msg = "Value must contain at least one item."
            else:
                if isinstance(value, str):
                    msg = "Value must not exceed maximum allowed length of"
                else:
                    msg = "Value must not exceed item count of"
            return f"{msg} {limit}"

        if min_len is not None and _length < min_len:
            raise ValueError(custom_message(min_len, "min"))

        if max_len is not None and _length > max_len:
            raise ValueError(custom_message(max_len, "max"))

    return value


def name_validator(value: T, max_len: int | None = None) -> T:
    """
    Validates a value according to these rules:
        - Letters, spaces, apostrophes, and dash allowed.
        - Must start with a letter.
        - Min and max lengths, if provided.

    Args:
        value (Any) The value to validate.
        min_len (int | None, optional): Minimum allowed length. Must be at least 1 if provided.
        max_len (int | None, optional): Maximum allowed length. Must be at least 1 if provided.

    Returns:
        Any: The original value.

    Raises:
        ValueError: If the value's length is less than `min_len`.
        ValueError: If the value's length exceeds `max_len`.
        ValueError: If the value does not a valid name.

    """
    if isinstance(value, str):
        value = length_validator(value, min_len=1, max_len=max_len)
        if not match(NAME_REGEX, value):
            raise ValueError(
                "Name contains invalid characters. Only letters, spaces, apostrophes, and dash allowed"
            )
    return value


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


def date_time_validator(
    value: T,
    allowed_format: str = "%m/%d/%Y",
    allow_past: bool = False,
    convert_to_date: bool = False,
) -> T | date:
    """
    Validates a value as a date compatible str and optionally converts to date object.

    Args:
        value (any): The value to validate.
        allowed_format: The expected datetime formats. Default is %m/%d/%Y
        allow_past: If past dates should be considered valid.
        convert_to_date: If True, converts string to date object. If False, returns original string.

    Returns:
        The original value (str) or converted date object depending on convert_to_date parameter.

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
            friendly_format = DATE_FORMAT_DESCRIPTIONS.get(
                allowed_format, allowed_format
            )
            raise ValueError(
                f"Value '{value}' does not match expected format: {friendly_format}"
            )

        if not allow_past:
            has_time = any(x in allowed_format for x in ["%H", "%M", "%S", "%I", "%p"])

            if has_time:
                if dt < datetime.now():
                    raise ValueError(f"Past dates are not allowed: {value}")
            else:
                if dt.date() < datetime.now().date():
                    raise ValueError(f"Past dates are not allowed: {value}")

        if convert_to_date:
            return dt.date()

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


def number_validator(
    value: T,
    precision: int = 2,
    allow_negative: bool = True,
    allow_zero: bool = True,
    cb: Callable[[T], bool] | None = None,
) -> T:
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
            raise ValueError("Value cannot be negative.")
        if not allow_zero and value == 0:
            raise ValueError("Value cannot be zero.")
        if isinstance(value, float) and len(str(value).split(".")[-1]) > precision:
            raise ValueError(f"Value must have at most {precision} decimal places.")

        if cb and not cb(value):
            raise ValueError("Value does not meet validation criteria.")
    return value


def float_validator(
    value: Any, precision: int = 2, allow_negative: bool = True, none_zero: bool = False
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
        if len(str(value).split(".")[-1]) > precision:
            raise ValueError(f"Value must have at most {precision} decimal places.")
        if not none_zero and value == 0:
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
