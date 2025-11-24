from datetime import datetime, date
from typing import Any

TIME_DIRECTIVES = ["%H", "%I", "%M", "%S", "%f", "%p", "%X", "%z", "%Z"]

def is_date(dt: Any) -> bool:
    """
    Checks if the provided value is a date or datetime object.

    Args:
        dt: The value to check.
    Returns:
        bool: True if the value is a date or datetime object, False otherwise.
    """
    if isinstance(dt, date):
        return True
    try:
        datetime.fromisoformat(dt)
        return True
    except Exception:
        return False

def format_date_as_string(dt: Any, date_format: str = "%m/%d/%Y") -> str:
    """Formats a `datetime.date` object as a string according to the specified format.

    Args:
        date (datetime.date): The date to format.
        date_format (str):  The format string to use for formatting.Defaults to "%m/%d/%Y". \n
        See "https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes" for format codes.

    Returns:
        str: The formatted date string.

    Raises:
        TypeError: If the provided `date` is not a `datetime.date` instance.
        ValueError: If the `date_format` is invalid.
    
    Examples:
        format_date_as_string(datetime.date(2025, 11, 23), "%Y-%m-%d")
        >>> '2025-11-23'
        format_date_as_string(datetime.date(2025, 11, 23, 15, 30), "%Y-%m-%d %H:%M")
        >>> '2025-11-23 15:30'
    """
    if not isinstance(dt, date):
        raise TypeError(f"Expected a datetime.date object, got {type(date)}")

    try:
        return dt.strftime(date_format)
    except Exception as e:
        raise ValueError(
            f"Invalid date format '{date_format}'/n" +
            "See https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes for format codes."
        )

def parse_date_from_string(date_str: Any, date_format: str = "%m/%d/%Y") -> date:
    f"""
    Parses a string into a `datetime.date` object according to the specified format.

    Args:
        date_str (Any): The value to parse. Must be a string representing a date.
        date_format (str, optional): The expected input format of the date string. Defaults to "%m/%d/%Y". \n
        See "https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes" for format codes.

    Returns:
        datetime.date: The parsed date object.
            - Returns `datetime.date` if the format contains only date components.
            - Returns `datetime.datetime` if the format includes time components.

    Raises:
        TypeError: If `date_str` is not a string.
        ValueError: If `date_str` does not match the expected format.

    Examples:
        >>> parse_date_or_datetime("11/23/2025")
        datetime.date(2025, 11, 23)
        >>> parse_date_or_datetime("2025-11-23 15:30", "%Y-%m-%d %H:%M")
        datetime.datetime(2025, 11, 23, 15, 30)
    """
    if not isinstance(date_str, str):
        raise TypeError(f"Expected a string, got {type(date_str)}")

    try:
        datetime.now().strftime(date_format)
    except Exception:
        raise ValueError(
            f"Invalid date format '{date_format}'/n" +
            "See https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes for format codes."
        )

    try:
        formated_dt =  datetime.strptime(date_str, date_format)
    except ValueError as e:
        raise ValueError(
            f"Date '{date_str}' does not match format '{date_format}': {e}"
            )
    if any(directive in date_format for directive in TIME_DIRECTIVES):
        return formated_dt
    return formated_dt.date()