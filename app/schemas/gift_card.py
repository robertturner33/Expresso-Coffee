from pydantic import BaseModel, field_validator, model_validator, Field
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_EVEN, InvalidOperation
import re


class Gift_Card_Create(BaseModel):
    code: str
    purchase_date: date
    initial_balance: Decimal
    remaining_balance: Decimal
    active: bool = Field(default=True)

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
            raise ValueError(
                "Code must be in format 'DDDD-DDDD-DDDD-DDDD' with alphanumeric characters."
            )
        return value

    @field_validator("purchase_date", mode="before")
    @classmethod
    def parse_mmddyyyy_dates(cls, value):
        """Validate and convert purchase_date to date object.

        Accepts either:
        - A date object (passed through after future validation)
        - A string in mm/dd/yyyy format (parsed and validated)

        Validates that the date is not in the future.
        Raises ValueError if format is invalid or date is in the future.
        """
        if isinstance(value, date):
            today = date.today()
            if value > today:
                raise ValueError("Purchase date cannot be in the future.")
            return value

        if not isinstance(value, str):
            raise ValueError(
                "Purchase date must be a string in mm/dd/yyyy format or a date object."
            )

        today = date.today()
        try:
            parsed_date = datetime.strptime(value, "%m/%d/%Y").date()
        except ValueError:
            raise ValueError(
                "Purchase date must be in mm/dd/yyyy format (e.g., 03/15/2025)."
            )

        if parsed_date > today:
            raise ValueError("Purchase date cannot be in the future.")

        return parsed_date

    @field_validator("initial_balance")
    @classmethod
    def valid_initial_balance(cls, value: Decimal):
        """Validate that the initial balance is positive.
        Args:
            value (Decimal): The initial balance to validate.
        Returns:
            Decimal: The validated initial balance.
        """
        # Coerce floats/ints/strings to Decimal safely
        try:
            value = Decimal(value)
        except (InvalidOperation, TypeError):
            raise ValueError("Invalid initial balance value.")

        if value <= Decimal("0") or (value % Decimal("5") != 0):
            raise ValueError(
                "Initial balance must be greater than zero and divisible by 5."
            )

        # enforce two-decimal precision using quantize
        try:
            quantized = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
        except InvalidOperation:
            raise ValueError("Initial balance supports up to two decimal places.")
        if quantized != value:
            raise ValueError("Initial balance supports up to two decimal places.")

        return value

    @field_validator("remaining_balance")
    @classmethod
    def valid_remaining_balance(cls, value: Decimal):
        """Validate that the remaining balance is non-negative and two-decimal precision.

        Args:
            value (Decimal): The remaining balance to validate.

        Returns:
            Decimal: The validated remaining balance.
        """
        try:
            value = Decimal(value)
        except (InvalidOperation, TypeError):
            raise ValueError("Invalid remaining balance value.")

        if value < Decimal("0"):
            raise ValueError("Remaining balance cannot be negative.")

        try:
            quantized = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
        except InvalidOperation:
            raise ValueError("Remaining balance supports up to two decimal places.")
        if quantized != value:
            raise ValueError("Remaining balance supports up to two decimal places.")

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
    
