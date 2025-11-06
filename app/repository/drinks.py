from __future__ import annotations
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from zoneinfo import ZoneInfo
from app.db import database_connector
from app.exceptions import BadRequest
from app.models.drinks import Drink
from app.models.ingredients import Ingredient
from app.validators.drinks import validate_payload

try:
    CENTRAL = ZoneInfo("America/Chicago")
except Exception:
    CENTRAL = timezone.utc


async def verify_ingredient_ids(session: AsyncSession, ids: Iterable[int]) -> None:
    """
    Ensure every provided ingredient id exists; otherwise raise BadRequest.
    No-op if ids is empty/None.
    """
    ids_list: List[int] = [int(i) for i in ids if i is not None]
    if not ids_list:
        return

    stmt = select(func.count(Ingredient.id)).where(Ingredient.id.in_(ids_list))
    res = await session.execute(stmt)
    found = int(res.scalar_one() or 0)

    if found != len(set(ids_list)):
        raise BadRequest("One or more ingredient ids are invalid")


class DrinksRepository:
    async def create_drink(self, data: Dict[str, Any]) -> Drink:
        """
        - Validate input per AC (validators.drinks.validate_payload)
        - Verify ingredient IDs exist (400 if any invalid)
        - Never insert sale_price (DB computed)
        - Set created_at/updated_at if those columns exist on the model
        """
        # 1) Validate + sanitize
        payload = validate_payload(dict(data))
        payload.pop("sale_price", None)  # generated column in DB

        # 2) Gather ingredient IDs for DB check
        ids: List[int] = []
        if payload.get("ingredients"):
            ids = [int(item["id"]) for item in payload["ingredients"]]

        # 3) Conditionally set timestamps (only if model actually has these attrs)
        now_ts = datetime.now(tz=CENTRAL)
        if hasattr(Drink, "created_at"):
            payload["created_at"] = now_ts
        if hasattr(Drink, "updated_at"):
            payload["updated_at"] = now_ts

        # 4) DB work
        async with database_connector.get_session() as session:
            await verify_ingredient_ids(session, ids)

            obj = Drink(**payload)  # ingredients setter will JSON-serialize
            session.add(obj)
            await session.flush()
            await session.refresh(obj)  # loads computed sale_price
            await session.commit()
            return obj


drinks_repository = DrinksRepository()
