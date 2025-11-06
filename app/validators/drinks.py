from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any, Dict, Iterable

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.exceptions import BadRequest
from app.models.ingredients import Ingredient


# --- constants ---
ALLOWED_NAME_RE = re.compile(r"^[A-Za-z0-9' ]{1,100}$")
ALLOWED_UNITS = {"tsp", "tbsp", "mL"}
ALLOWED_TYPES = {
    "coffee", "espresso", "latte", "cappuccino", "macchiato", "americano", "mocha",
    "café au lait", "cafe au lait", "cortado", "affogato", "flat white", "mocha latte",
    "red eye", "black eye", "long black", "doppio", "breve", "vienna", "iced coffee",
    "iced latte", "cold brew", "nitro cold brew", "frappé", "frappe",
    "herbal tea", "black tea", "white tea", "rooibos tea", "matcha tea",
    "oolong tea", "chai tea", "green tea",
}


# --- helpers ---
def _require(condition: bool) -> None:
    if not condition:
        raise BadRequest


def as_float_2dp_strict(value: Any, field: str) -> float:
    """
    Accept anything numeric-ish, but enforce exactly 2 decimal places.
    Returns a float (since your models use float).
    """
    try:
        d = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise BadRequest(f"{field} must be a number with exactly 2 decimal places")

    q = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if q != d:
        raise BadRequest(f"{field} must have exactly 2 decimal places")
    return float(q)


def as_int(value: Any, field: str) -> int:
    try:
        iv = int(value)
    except (TypeError, ValueError):
        raise BadRequest(f"{field} must be a whole number")
    return iv


def validate_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validates the incoming dict per AC and returns a sanitized dict
    (still using floats) ready for repository insert.
    """
    # active
    _require("active" in data, "active is required")
    _require(isinstance(data["active"], bool), "active must be boolean")

    # name
    name = str(data.get("name", "")).strip()
    _require(bool(name), "name is required")
    _require(bool(ALLOWED_NAME_RE.fullmatch(name)),
             "name can include only letters, numbers, spaces, and apostrophes (max 100)")

    # description
    desc = str(data.get("description", "")).strip()
    _require(bool(desc), "description is required")
    _require(len(desc) <= 200, "description max length is 200 characters")

    # type
    drink_type = str(data.get("type", "")).strip().lower()
    _require(bool(drink_type), "type is required")
    _require(drink_type in ALLOWED_TYPES, "type is not allowed")

    # production_cost (exactly 2 dp)
    prod_cost = as_float_2dp_strict(data.get("production_cost"), "production_cost")

    # mark_up_percentage (whole number; interpret as percentage)
    mup = as_int(data.get("mark_up_percentage"), "mark_up_percentage")
    _require(0 <= mup <= 500, "mark_up_percentage must be between 0 and 500")

    # ingredients list (optional)
    ingredients = data.get("ingredients")
    if ingredients is not None:
        _require(isinstance(ingredients, list), "ingredients must be a list")
        for idx, item in enumerate(ingredients, 1):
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
            _require(unit in ALLOWED_UNITS,
                     f"ingredients[{idx}].unit must be one of {sorted(ALLOWED_UNITS)}")

    return {
        "active": data["active"],
        "name": name,
        "description": desc,
        "type": drink_type,
        "production_cost": prod_cost,
        "mark_up_percentage": mup,
        "ingredients": ingredients,  # model property will JSON-serialize
    }


async def verify_ingredient_ids(session: AsyncSession, ids: Iterable[int]) -> None:
    """Ensure every provided ingredient id exists; else raise BadRequest."""
    ids = list(set(int(i) for i in ids if i is not None))
    if not ids:
        return
    stmt = select(func.count(Ingredient.id)).where(Ingredient.id.in_(ids))
    res = await session.execute(stmt)
    found = int(res.scalar_one() or 0)
    if found != len(ids):
        raise BadRequest("One or more ingredient ids are invalid")
