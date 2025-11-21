""""""

from enum import Enum


class ProductTypeEnum(str, Enum):
    BAKED_GOOD = "baked good"
    DRINK = "drink"
    MERCHANDISE = "merchandise"


class PurchasePaymentTypeEnum(str, Enum):
    CASH = "cash"
    DEBIT = "debit"
    CREDIT = "credit"
    GIFT_CARD = "gift_card"
