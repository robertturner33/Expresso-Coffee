from pydantic import BaseModel, Field, field_validator, ValidationInfo
from datetime import date
import re


class PromoCreate(BaseModel):
    name: str
    description: str
    type: str
    amount: float = Field(gt=0)
    start_date: date
    end_date: date
    
    @field_validator("name")
    @classmethod
    def valid_name(cls,value:str):
        if not re.fullmatch(r"[A-Z0-9]+",value):
            raise ValueError("Promo Code should include only capital letters and numbers.")
        if len(value) > 25:
            raise ValueError("Promo Code can not be longer than 25 characters")
        return value
    
    @field_validator("description")
    @classmethod
    def valid_description(cls,value:str):
        if len(value) > 75:
            raise ValueError("Promo Code can not be longer than 75 characters")
        if not re.fullmatch(r"[A-Za-z0-9 ]+", value):
            raise ValueError("Description should include only letters, numbers and spaces.")
        return value
    
    @field_validator("type")
    @classmethod
    def valid_type(cls,value:str): 
        if value not in ["flat", "percent"]:
            raise ValueError("Type must be either 'flat' or 'percent'.")
        return value
    
    @field_validator("amount")
    @classmethod
    def valid_amount(cls, value: float, info: ValidationInfo):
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
    def valid_start_date(cls, value: date):
        if not isinstance(value, date):
            raise ValueError("Start date must be a valid date in mm/dd/yyyy format.")
        return value
    @field_validator("end_date")
    @classmethod
    def valid_end_date(cls, value: date, info: ValidationInfo):
        start_date = info.data.get("start_date")
        if not isinstance(value, date):
            raise ValueError("End date must be a valid date in mm/dd/yyyy format.")
        if start_date and value <= start_date:
            raise ValueError("End date must occur after start date.")
        return value

class PromoCodeRead(PromoCreate):
    model_config = {"from_attributes": True}
    id: int












# Created and updated timestamps are added to the model and data structure for auditing purposes.

# Add field: minimum_purchase_amount

# Note from PO: all promos should have a minimum purchase amount for the promo to be eligible

# Given a request is received, the request is validated using the rules described below.

# Given the request is valid, the created and updated timestamps (central) are set to the current date / time by the system.

# Validation Rules:

# id (key, autonumbered, unique)

# name

# required

# capital letters and numbers only

# max length 25

# description

# required

# alphanumeric, spaces, punctuation

# max length 75

# type

# required

# either “flat” or “percent”

# amount

# required

# whole number only when type is percent

# supports two decimal precision when type is flat

# start date

# required

# mm/dd/yyyy format

# end date

# required

# mm/dd/yyyy format

# must occur after start date