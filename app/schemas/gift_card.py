from pydantic import BaseModel, Field, field_validator, model_validator
from datetime import date
import re



class Gift_Card_Create(BaseModel):
    code: str
    purchase_date: date
    initial_balance: float = Field(gt=0)
    remaining_balance: float = Field(ge=0)
    active: bool

    @field_validator("code")
    @classmethod
    def valid_code(cls, value: str):
        """Validate the gift card code format.
        Args:
            value (str): The gift card code to validate.
        Returns:
            str: The validated gift card code.
        """
        pattern = r"[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}"
        if not re.fullmatch(pattern, value):
            raise ValueError("Code must be in format 'DDDD-DDDD-DDDD-DDDD' with alphanumeric characters.")
        return value

    @field_validator("purchase_date")
    @classmethod 
    def valid_purchase_date(cls, value: date):
        """Validate that the purchase date is not in the future.
        Args:
            value (date): The purchase date to validate.
        Returns:
            date: The validated purchase date."""
        today = date.today()
        if value > today:
            raise ValueError("Purchase date cannot be in the future.")
        return value
    
    @field_validator("initial_balance")
    @classmethod
    def valid_initial_balance(cls, value: float):
        """Validate that the initial balance is positive.
        Args:
            value (float): The initial balance to validate.
            Returns:
            float: The validated initial balance."""
        if value <= 0 or value % 5 != 0:
            raise ValueError("Initial balance must be greater than zero and divisible by 5.")
        return value
    
    @field_validator("remaining_balance")
    @classmethod
    def valid_remaining_balance(cls, value: float):
        """Validate that the remaining balance is non-negative.

        Args:
            value (float): The remaining balance to validate.
        Returns:
            float: The validated remaining balance.
        """
        if value < 0:
            raise ValueError("Remaining balance cannot be negative.")
        return value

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



class Gift_Card_Read(Gift_Card_Create):
    model_config = {"from_attributes": True}
    id: int

