"""Module containing all promo code data objects"""
from pydantic import Field, BeforeValidator, AfterValidator, model_validator
from datetime import date
from typing import Annotated
from ..utils.date_time import parse_date_from_string
from ..validators import (
    date_time_validator,
    number_validator,
    regex_validator,
    name_validator
)
from ..enums import PromoCodeType
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates
from ..utils.date_time import format_date_as_string
from .base import PlainSerializer 


class PromoCreate(ModelCreateSchema):
    name: Annotated[
        str, 
        AfterValidator(lambda x: name_validator(x, max_len=25)),
        BeforeValidator(lambda v: regex_validator(v, pattern=r"^[A-Z0-9]+$"))
    ] = Field()
    description: Annotated[
        str,
        AfterValidator(lambda x: name_validator(x, max_len=75)),
        BeforeValidator(lambda v: regex_validator(v, pattern=r"^[A-Za-z0-9 %.,!'-]+$"))
    ] = Field()
    type: PromoCodeType = Field()
    amount: Annotated[
        float,
        BeforeValidator(lambda v: number_validator(v, precision=2, allow_zero=False, allow_negative=False))
    ] = Field()
    start_date: Annotated[
        date,
        BeforeValidator(lambda v: date_time_validator(v, allowed_format="%m/%d/%Y"))
    ] = Field()
    end_date: Annotated[
        date,
        BeforeValidator(lambda v: date_time_validator(v, allowed_format="%m/%d/%Y"))
    ] = Field()
    minimum_purchase_amount: Annotated[
        float,
        BeforeValidator(lambda v: number_validator(v, precision=2, allow_zero=False, allow_negative=False))
    ] = Field()

    @model_validator(mode="after")
    def validate_dates_and_amount(self):
        """Validate that end_date is after start_date and amount follows type rules.
        
        Returns:
            PromoCreate: The validated instance.
            
        Raises:
            ValueError: If validation fails.
        """
        # Validate dates
        if self.end_date <= self.start_date:
            raise ValueError("End date must occur after start date.")
        
        # Validate amount based on type
        if self.type == PromoCodeType.PERCENT:
            if not float(self.amount).is_integer():
                raise ValueError("Amount must be a whole number when type is 'percent'.")
        elif self.type == PromoCodeType.FLAT:
            if self.amount <= 0:
                raise ValueError("Amount must be greater than 0.")
        
        return self


class PromoCodeRead(ModelReadSchemaWithIDDates):
    name: str = Field()
    description: str = Field()
    type: PromoCodeType = Field()
    amount: float = Field()
    start_date: Annotated[date, PlainSerializer(format_date_as_string)] = Field()
    end_date: Annotated[date, PlainSerializer(format_date_as_string)] = Field()
    minimum_purchase_amount: float = Field()
