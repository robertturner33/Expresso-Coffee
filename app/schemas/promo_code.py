"""Pydantic schemas and validators for promo code creation and reading.

This module defines the request/response models for promo codes and
contains field validators that enforce business rules such as:
- promo code name character set and length
- description character set and length
- promo type values
- amount precision and integer rules depending on type
- date validation and ordering
- minimum purchase amount rules

Validators raise ValueError on invalid input which Pydantic converts to
validation errors returned by FastAPI.
"""

from pydantic import BaseModel, Field, field_validator, ValidationInfo
from datetime import datetime
import re


class PromoCreate(BaseModel):
    name: str
    description: str
    type: str
    amount: float = Field(gt=0)
    start_date: datetime
    end_date: datetime
    minimum_purchase_amount: float = Field(gt=0) 
    
    @field_validator("name")
    @classmethod
    def valid_name(cls,value:str):
        """Validate the promo code name.

        Rules:
        - Only uppercase letters A-Z and digits 0-9 are allowed.
        - Maximum length is 25 characters.

        Raises:
            ValueError: if the name contains invalid characters or is too long.

        Returns:
            str: the validated name (unchanged).
        """
        if not re.fullmatch(r"[A-Z0-9]+",value):
            raise ValueError("Promo Code should include only capital letters and numbers.")
        if len(value) > 25:
            raise ValueError("Promo Code can not be longer than 25 characters.")
        return value
    
    @field_validator("description")
    @classmethod
    def valid_description(cls,value:str):
        """Validate the promo description.

        Rules:
        - Maximum length is 75 characters.
        - Allows letters, digits, spaces and common punctuation (space, %, . , ! ' -).

        Raises:
            ValueError: if the description is too long or contains disallowed characters.

        Returns:
            str: the validated description.
        """
        if len(value) > 75:
            raise ValueError("Promo Code can not be longer than 75 characters.")
        if not re.fullmatch(r"[A-Za-z0-9 %.,!'-]+", value):
            raise ValueError("Description should include only letters, numbers and spaces.")
        return value
    
    @field_validator("type")
    @classmethod
    def valid_type(cls,value:str): 
        """Validate promo type.

        Accepts 'flat' or 'percent' (case-insensitive) and returns the
        lowercase normalized value.

        Raises:
            ValueError: when the type is not one of the allowed values.

        Returns:
            str: normalized lower-case type ('flat' or 'percent').
        """
        if value.lower() not in ["flat", "percent"]:
            raise ValueError("Type must be either 'flat' or 'percent'.")
        return value.lower()
    
    @field_validator("amount")
    @classmethod
    def valid_amount(cls, value: float, info: ValidationInfo):
        """Validate amount according to promo type rules.

        - If type == 'percent': amount must be a whole number (no fractional part).
        - If type == 'flat': amount may have up to two decimal places.

        Args:
            value (float): provided amount value
            info (ValidationInfo): pydantic validation context (used to access other fields)

        Raises:
            ValueError: when the amount does not conform to the type-specific rules.

        Returns:
            float: the validated amount.
        """
        promo_type = info.data.get("type")
        if promo_type == "percent":
            if not value.is_integer():
                raise ValueError("Amount must be a whole number when type is 'percent'.")
        if promo_type == "flat":
            if round(value, 2) != value:
                raise ValueError("Amount only supports two decimal precision when type is 'flat'.")
        return value
    @field_validator("start_date")
    @classmethod
    def valid_start_date(cls, value: datetime):
        """Validate the start date is a datetime instance.

        Raises:
            ValueError: when the value is not a datetime instance.

        Returns:
            datetime: the validated start date.
        """
        if not isinstance(value, datetime):
            raise ValueError("Start date must be a valid date in mm/dd/yyyy format.")
        return value
    @field_validator("end_date")
    @classmethod
    def valid_end_date(cls, value: datetime, info: ValidationInfo):
        """Validate the end date is after the start date.

        Ensures value is a datetime and (if start_date provided) the end date
        occurs after the start date.

        Raises:
            ValueError: when the end date is not a datetime or not after start_date.

        Returns:
            datetime: the validated end date.
        """
        start_date = info.data.get("start_date")
        if not isinstance(value, datetime):
            raise ValueError("End date must be a valid date in mm/dd/yyyy format.")
        if start_date and value <= start_date:
            raise ValueError("End date must occur after start date.")
        return value
    @field_validator("minimum_purchase_amount")
    @classmethod
    def valid_minimum_purchase_amount(cls, value: float):
        """Validate minimum purchase amount.

        The value must be non-negative (strictly greater than or equal to 0).

        Raises:
            ValueError: when the minimum purchase amount is negative.

        Returns:
            float: the validated minimum purchase amount.
        """
        if value < 0:
            raise ValueError("Minimum purchase amount must be entered and be above $0.")
        return value

class PromoCodeRead(PromoCreate):
    model_config = {"from_attributes": True}
    id: int