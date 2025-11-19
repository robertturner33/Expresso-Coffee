""""""
from enum import Enum

class ProductTypeEnum(str, Enum):
    BAKED_GOOD = "baked good"
    DRINK = "drink"
    MERCHANDISE = "merchandise"

class PromoCodeType(str, Enum):
    PERCENTAGE = "percentage"
    FLAT = "flat"
    