from datetime import datetime, date
import re
<<<<<<< HEAD
from typing import Any
from enum import Enum
from pydantic import ValidationInfo
=======
from re import fullmatch, compile, match
from typing import Any, TypeVar
>>>>>>> 8ce1bee6d55375a617b0313464b1accfde36d773

T = TypeVar('T')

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

def length_validator(value: T , min_len: int | None = None, max_len: int | None = None) -> T:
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
            raise ValueError("Must provide at least one argument for 'min_len' or 'max_len'.")
    
        if isinstance(value, int):
            value = str(abs(value))  #type: ignore
        try:
            _length = len(value) #type: ignore
        except TypeError:
            raise ValueError(f"Value of type {type(value)} is not supported.")

        def custom_message(limit, limit_type):
            if limit_type == 'min':
                if isinstance(value, str):
                    msg =  "Value does not meet minimum required length of"
                else:
                    msg = "Value must contain at least one item."
            else:
                if isinstance(value, str):
                    msg =  "Value must not exceed maximum allowed length of"
                else:
                    msg = "Value must not exceed item count of"
            return f"{msg} {limit}"



        if min_len is not None and _length < min_len:
            raise ValueError(custom_message(min_len, 'min'))

        if max_len is not None and _length > max_len:
            raise ValueError(custom_message(max_len, 'max'))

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
        value =  length_validator(value, min_len=1, max_len=max_len)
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

def float_validator(value: Any, precision: int = 2, allow_negative: bool = True ) -> float | None:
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
