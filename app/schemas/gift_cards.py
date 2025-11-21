from pydantic import BaseModel, model_validator, Field, BeforeValidator
from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Optional
from ..validators import (
    gift_card_code_validator,
    gift_card_initial_balance_validator,
    remaining_balance_validator,
    gf_mmddyyyy_dates_validator,
)


class Gift_Card_Create(BaseModel):
    code: Annotated[str, BeforeValidator(gift_card_code_validator)]
    purchase_date: Annotated[date, BeforeValidator(gf_mmddyyyy_dates_validator)]
    initial_balance: Annotated[
        float, BeforeValidator(gift_card_initial_balance_validator)
    ]
    remaining_balance: Annotated[float, BeforeValidator(remaining_balance_validator)]
    active: bool = Field(default=True)


    @model_validator(mode="after")
    def set_active_from_balance(self):
        """After validation, set `active` to False when remaining_balance is 0.
        args:
            self (Gift_Card_Create): The validated Gift_Card_Create instance.
        returns:
            Gift_Card_Create: The instance with `active` possibly updated.
        """
        if getattr(self, "remaining_balance", None) == 0:
            self.active = False
        return self


class Gift_Card_Update(BaseModel):
    code: Annotated[Optional[str], BeforeValidator(gift_card_code_validator)] = None
    purchase_date: Annotated[Optional[date], BeforeValidator(gf_mmddyyyy_dates_validator)] = None
    initial_balance: Annotated[
        Optional[float], BeforeValidator(gift_card_initial_balance_validator)
    ] = None
    remaining_balance: Annotated[Optional[float], BeforeValidator(remaining_balance_validator)] = None
    active: Optional[bool] = None

    @model_validator(mode="after")
    def set_active_from_balance(self):
        """After validation, set `active` to False when remaining_balance is 0.
        args:
            self (Gift_Card_Update): The validated Gift_Card_Update instance.
        returns:
            Gift_Card_Update: The instance with `active` possibly updated.
        """
        if getattr(self, "remaining_balance", None) == 0:
            self.active = False
        return self


class Gift_Card_Read(Gift_Card_Create):
    model_config = {"from_attributes": True}
    id: int
    created_at: datetime
    updated_at: datetime
