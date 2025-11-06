from __future__ import annotations
from datetime import datetime
from zoneinfo import ZoneInfo
from typing import Dict, Any, List
from app.db import database_connector
from app.models.drinks import Drink
from app.validators.drinks import validate_payload, verify_ingredient_ids

CENTRAL = ZoneInfo("America/Chicago")


class DrinksRepository:
    async def create_drink(self, data: Dict[str, Any]) -> Drink:
        """
        - Validates input per AC
        - Verifies all ingredient IDs exist (400 if any invalid)
        - Sets created_at/updated_at (Central) on the model
        - Never inserts sale_price (DB computed); flush+refresh to load it
        """
        payload = validate_payload(dict(data))
        payload.pop("sale_price", None)

        
        ids: List[int] = []
        if payload.get("ingredients"):
            ids = [int(item["id"]) for item in payload["ingredients"]]

        now_cst = datetime.now(tz=CENTRAL)
        payload["created_at"] = now_cst
        payload["updated_at"] = now_cst

        async with database_connector.get_session() as session:
            await verify_ingredient_ids(session, ids)
            obj = Drink(**payload)
            session.add(obj)
            await session.flush()  
            await session.refresh(obj)  
            await session.commit()
            return obj

drinks_repository = DrinksRepository()
