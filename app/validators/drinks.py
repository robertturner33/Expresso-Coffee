from __future__ import annotations
from typing import Any, Dict
import re
from app.exceptions import BadRequest

# ----------------------------
# Constants
# ----------------------------
ALLOWED_NAME_RE = re.compile(r"^[A-Za-z0-9' ]{1,100}$")

ALLOWED_UNITS: set[str] = {"tsp", "tbsp", "mL"}

ALLOWED_TYPES: set[str] = {
    "coffee", "espresso", "latte", "cappuccino", "macchiato", "americano", "mocha",
    "café au lait", "cafe au lait", "cortado", "affogato", "flat white", "mocha latte",
    "red eye", "black eye", "long black", "doppio", "breve", "vienna", "iced coffee",
    "iced latte", "cold brew", "nitro cold brew", "frappé", "frappe",
    "herbal tea", "black tea", "white tea", "rooibos tea", "matcha tea",
    "oolong tea", "chai tea", "green tea",
}


# ----------------------------
# Helpers
# ----------------------------
def _require(condition: bool, msg: str) -> None:
    """Raise BadRequest with message if condition is False."""
    if not condition:
        raise BadRequest(msg)


def _as_bool(value: Any, field: str) -> bool:
    """Coerce and validate a strict boolean."""
    if isinstance(value, bool):
        return value
    raise BadRequest(f"{field} must be boolean")


def _as_float_2dp(value: Any, field: str) -> float:
    """
    Accept numeric input and round to 2 decimal places (keeps float type).
    AC = “two decimal precision” — rounding is acceptable here.
    """
    try:
        f = float(value)
    except (TypeError, ValueError):
        raise BadRequest(f"{field} must be a number")
    return round(f, 2)


def _as_int(value: Any, field: str) -> int:
    """Coerce to int or raise."""
    try:
        return int(value)
    except (TypeError, ValueError):
        raise BadRequest(f"{field} must be a whole number")


# ----------------------------
# Main validator
# ----------------------------
def validate_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate incoming Drink payload per AC and return a sanitized dict
    (floats preserved, production_cost rounded to 2dp) ready for repo insert.
    NOTE: Does NOT verify ingredient IDs exist; that belongs in the repository
    (DB-layer) via a separate step.
    """
    # active
    _require("active" in data, "active is required")
    active = _as_bool(data["active"], "active")

    # name
    name = str(data.get("name", "")).strip()
    _require(bool(name), "name is required")
    _require(
        bool(ALLOWED_NAME_RE.fullmatch(name)),
        "name can include only letters, numbers, spaces, and apostrophes (max 100)",
    )

    # description
    desc = str(data.get("description", "")).strip()
    _require(bool(desc), "description is required")
    _require(len(desc) <= 200, "description max length is 200 characters")

    # type
    drink_type = str(data.get("type", "")).strip().lower()
    _require(bool(drink_type), "type is required")
    _require(drink_type in ALLOWED_TYPES, "type is not allowed")

    # production_cost (rounded to 2 dp)
    prod_cost = _as_float_2dp(data.get("production_cost"), "production_cost")

    # mark_up_percentage (whole number; 0–500)
    mup = _as_int(data.get("mark_up_percentage"), "mark_up_percentage")
    _require(0 <= mup <= 500, "mark_up_percentage must be between 0 and 500")

    # ingredients list (optional)
    ingredients = data.get("ingredients")
    if ingredients is not None:
        _require(isinstance(ingredients, list), "ingredients must be a list")
        for idx, item in enumerate(ingredients, start=1):
            _require(isinstance(item, dict), f"ingredients[{idx}] must be an object")
            _require("id" in item, f"ingredients[{idx}].id is required")
            _require("amount" in item, f"ingredients[{idx}].amount is required")
            _require("unit" in item, f"ingredients[{idx}].unit is required")

            # amount numeric-ish
            try:
                float(item["amount"])
            except (TypeError, ValueError):
                raise BadRequest(f"ingredients[{idx}].amount must be numeric")

            unit = str(item["unit"]).strip()
            _require(
                unit in ALLOWED_UNITS,
                f"ingredients[{idx}].unit must be one of {sorted(ALLOWED_UNITS)}",
            )

    # sanitized output
    clean: Dict[str, Any] = {
        "active": active,
        "name": name,
        "description": desc,
        "type": drink_type,
        "production_cost": prod_cost,
        "mark_up_percentage": mup,
        "ingredients": ingredients,
    }
    return clean
