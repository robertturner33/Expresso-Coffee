import datetime
from typing import Any
def is_date(date: Any) -> bool:
    """
    Checks if the provided value is a date or datetime object.

    Args:
        date: The value to check.
    Returns:
        bool: True if the value is a date or datetime object, False otherwise.
    """
    if isinstance(date, (datetime.date, datetime.datetime)):
        return True
    try:
        datetime.datetime.fromisoformat(date)
        return True
    except (ValueError, TypeError):
        return False


def format_date(date_time: datetime.datetime | str, fmt: str) -> str:
    """
    Convert an ISO8601 date string into the provided format.
    Example fmt: "%m/%d/%Y"
    """
    date = (
        datetime.datetime.fromisoformat(date_time.strip().rstrip("'")) 
        if isinstance(date_time, str)  
        else date_time
    )
    
    return date.strftime(fmt)