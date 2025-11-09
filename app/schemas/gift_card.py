from pydantic import BaseModel, Field, field_validator, model_validator
from datetime import date
import re



class Gift_Card_Create(BaseModel):
    code: str
    purchase_date: date
    initial_balance: float = Field(gt=0)
    # allow zero remaining balance so we can mark the card inactive
    remaining_balance: float = Field(ge=0)
    active: bool

    @field_validator("code")
    @classmethod
    def valid_code(cls, value: str):
        """Validate the gift card code format.

        Expected format: "DDDD-DDDD-DDDD-DDDD" where each D is an
        alphanumeric character (A-Z, a-z, 0-9). The validator performs a
        full-match and raises ValueError on invalid input.

        Examples of valid codes:
        - "1A2b-3C4d-5E6f-7G8h"
        - "ABCD-EFGH-IJKL-MNOP"
        """
        pattern = r"[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}"
        if not re.fullmatch(pattern, value):
            raise ValueError("Code must be in format 'DDDD-DDDD-DDDD-DDDD' with alphanumeric characters.")
        return value

    @field_validator("purchase_date")
    @classmethod 
    def valid_purchase_date(cls, value: date):
        """Validate that the purchase date is not in the future."""
        today = date.today()
        if value > today:
            raise ValueError("Purchase date cannot be in the future.")
        return value
    
    @field_validator("initial_balance")
    @classmethod
    def valid_initial_balance(cls, value: float):
        """Validate that the initial balance is positive."""
        if value <= 0 or value % 5 != 0:
            raise ValueError("Initial balance must be greater than zero and divisible by 5.")
        return value
    @field_validator("remaining_balance")
    @classmethod
    def valid_remaining_balance(cls, value: float):
        """Validate that the remaining balance is non-negative.

        This validator only enforces the non-negative rule. The instance
        level side-effect of switching `active` to False when the balance
        is zero is handled in a model-level validator below (runs after
        all fields are validated).
        """
        if value < 0:
            raise ValueError("Remaining balance cannot be negative.")
        return value

    @model_validator(mode="after")
    def set_active_from_balance(self):
        """After validation, set `active` to False when remaining_balance is 0.

        Using a model-level (after) validator allows us to mutate the
        instance safely rather than modifying a class attribute.
        """
        if getattr(self, "remaining_balance", None) == 0:
            self.active = False
        return self



class Gift_Card_Read(Gift_Card_Create):
    model_config = {"from_attributes": True}
    id: int

