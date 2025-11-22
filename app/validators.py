from datetime import datetime, date
import re
from typing import Any
from enum import Enum
from pydantic import ValidationInfo


def non_empty_str_validator(val: Any) -> str | None:
    if val == None:
        return
    if not isinstance(val, str):
        raise TypeError("Value must be string.")
    if not len(val):
        raise ValueError("Value must be string.")
    return val


def promo_code_name_validator(name: Any, max_length: int | None = 25) -> str | None:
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


def promo_card_amount_validator(value: float, info: ValidationInfo):
    """Validate amount according to promo type rules.

    Args:
        value (float): provided amount value
        info (ValidationInfo): pydantic validation context (used to access other fields)

    Raises:
        ValueError: when the amount does not conform to the type-specific rules.

    Returns:
        float: the validated amount.
    """
    promo_type = None
    try:
        promo_type = info.data.get("type")
    except Exception:
        promo_type = None

    if isinstance(promo_type, Enum):
        promo_type = promo_type.value

    if value is None:
        return value
    if value <= 0:
        raise ValueError("Amount must be greater than 0.")
    if promo_type == "percent":
        if not float(value).is_integer():
            raise ValueError("Amount must be a whole number when type is 'percent'.")

    if promo_type == "flat":
        if round(value, 2) != value:
            raise ValueError(
                "Amount only supports two decimal precision when type is 'flat'."
            )

    return value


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


def email_validator(email: Any) -> str | None:
    """
    Validates that a string is a properly formatted email address.

    Args:
        email: The email string to validate.

    Returns:
        The same email string if valid.

    Raises:
        ValueError: If the email is not valid.
    """
    if email == None:
        return
    if not isinstance(email, str):
        raise TypeError("Email must be a string.")

    if not len(email):
        raise ValueError("Email cannot be empty.")
    email = email.strip()

    pattern = re.compile(r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]+$)")

    if not pattern.match(email):
        raise ValueError(f"Invalid email address: {email}")

    return email.lower()


def phone_number_validator(phone: Any) -> str | None:
    """
    Validates U.S. phone numbers in these formats:
      - 1234567890
      - (123) 456-7890
      - 123-456-7890
      - 123.456.7890
    Returns the phone number as-is if valid, otherwise raises ValueError.
    """
    if phone == None:
        return
    if not isinstance(phone, str):
        raise TypeError("Phone must be a valid string or number")
    elif isinstance(phone, int):
        phone = str(phone)
    pattern = re.compile(
        r"^(\d{10}|"
        r"\(\d{3}\) \d{3}-\d{4}|"
        r"\d{3}-\d{3}-\d{4}|"
        r"\d{3}\.\d{3}\.\d{4})$"
    )

    if not pattern.match(phone):
        raise ValueError(f"Invalid phone number format: {phone}")
    return phone


def date_validator(date_str: Any | None, allow_past: bool = False) -> datetime | None:
    """
    Validates and converts a string or datetime object into a datetime.datetime instance.

    Args:
        date: A string representing a date (e.g. "2025-11-06" or "2025-11-06T14:30:00"),
              or an existing datetime.datetime object.

    Returns:
        A datetime.datetime object.

    Raises:
        ValueError: If the input string cannot be parsed into a valid datetime.
        TypeError: If the input type is not str or datetime.
    """
    if date_str is None:
        return
    if isinstance(date_str, datetime):
        _date = date_str

    if isinstance(date_str, date):
        _date = datetime(date_str.year, date_str.month, date_str.day)

    if isinstance(date_str, str):
        try:
            return datetime.fromisoformat(date_str)
        except ValueError:
            _date = None
            for fmt in (
                "%m/%d/%Y",
                "%m/%d/%Y %H:%M:%S",
                "%m-%d-%Y",
                "%m-%d-%Y %H:%M:%S",
            ):
                try:
                    _date = datetime.strptime(date_str, fmt)
                    break
                except ValueError:
                    continue
            if _date is None:
                raise ValueError(
                    f"Date string '{date_str}' is not in a recognized format."
                )
    if not allow_past and _date < datetime.now():
        raise ValueError("Date cannot be in the past.")
    return _date


def zip_code_validator(zip_code: Any) -> str | None:
    """
    Validates US ZIP codes in formats:
      - 12345
      - 12345-6789
    Returns the ZIP code if valid, otherwise raises a ValueError.
    """
    if zip_code == None:
        return
    if not isinstance(zip_code, str):
        raise TypeError("Zip must be a valid string or number")
    elif isinstance(zip_code, int):
        zip_code = str(int)

    pattern = r"^\d{5}(-\d{4})?$"
    if not re.match(pattern, zip_code):
        raise ValueError(f"Invalid ZIP code format: {zip_code}")
    return zip_code


def positive_num_validator(value: Any) -> float | int | None:
    """
    Validates that a value is a positive number.

    Args:
        value: The value to validate.
    Returns:
        The same value as a float or int if valid.
    Raises:
        ValueError: If the value is not positive.
    """
    if value is None:
        return
    if isinstance(value, (int, float)):
        if value < 0:
            raise ValueError("Value must be positive.")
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


def date_format_validator(value: Any, fmt: str = "%m/%d/%Y") -> date | None:
    if not value:
        return
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return datetime.strptime(value, fmt).date()
        except Exception:
            raise ValueError("Date must be in mm/dd/yyyy format (e.g. 03/15/2025).")
    raise ValueError("Date must be a date object or string representation of a date.")


def gift_card_code_validator(code: str):
    """Validate the gift card code format.
    Args:
        value (str): The gift card code to validate.
    Returns:
        str: The validated gift card code.
    """
    pattern = r"[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}"
    if not re.fullmatch(pattern, code):
        raise ValueError(
            "Code must be in format 'DDDD-DDDD-DDDD-DDDD' with alphanumeric characters."
        )
    return code


def gift_card_initial_balance_validator(value: Any):
    """Validate that the initial balance is positive.
    Args:
        value (Any): The initial balance to validate (accepts float, int, or str).
    Returns:
        float: The validated initial balance.
    """
    try:
        value = float(value)
    except (TypeError, ValueError):
        raise ValueError("Invalid initial balance value.")

    if value <= 0 or (value % 5 != 0):
        raise ValueError(
            "Initial balance must be greater than zero and divisible by 5."
        )

    # Check for at most two decimal places
    if round(value, 2) != value:
        raise ValueError("Initial balance supports up to two decimal places.")

    return value


def remaining_balance_validator(value: Any):
    """Validate that the remaining balance is non-negative and two-decimal precision.

    Args:
        value (Any): The remaining balance to validate (accepts float, int, or str).

    Returns:
        float: The validated remaining balance.
    """
    try:
        value = float(value)
    except (TypeError, ValueError):
        raise ValueError("Invalid remaining balance value.")

    if value < 0:
        raise ValueError("Remaining balance cannot be negative.")

    # Check for at most two decimal places
    if round(value, 2) != value:
        raise ValueError("Remaining balance supports up to two decimal places.")

    return value


def gf_mmddyyyy_dates_validator(value: Any):
    """Validate and convert purchase_date to date object.

    Accepts either:
    - A date object (passed through after future validation)
    - A string in mm/dd/yyyy format (parsed and validated)

    Validates that the date is not in the future.
    Raises ValueError if format is invalid or date is in the future.
    """
    if isinstance(value, date):
        today = date.today()
        if value > today:
            raise ValueError("Purchase date cannot be in the future.")
        return value

    if not isinstance(value, str):
        raise ValueError(
            "Purchase date must be a string in mm/dd/yyyy format or a date object."
        )

    today = date.today()
    try:
        parsed_date = datetime.strptime(value, "%m/%d/%Y").date()
    except ValueError:
        raise ValueError(
            "Purchase date must be in mm/dd/yyyy format (e.g., 03/15/2025)."
        )

    if parsed_date > today:
        raise ValueError("Purchase date cannot be in the future.")

    return parsed_date


def list_len_validator(lst: list | None, limit: int) -> list | None:
    if not isinstance(lst, list):
        return
    if len(lst) > limit:
        raise ValueError("You cannot have more than 3 items.")
    return lst
