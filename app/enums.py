""""""

from enum import Enum


class ProductTypeEnum(str, Enum):
    BAKED_GOOD = "baked good"
    DRINK = "drink"
    MERCHANDISE = "merchandise"
class PromoCodeType(str, Enum):
    PERCENT = "percent"
    FLAT = "flat"


class PurchasePaymentTypeEnum(str, Enum):
    CASH = "cash"
    DEBIT = "debit"
    CREDIT = "credit"
    GIFT_CARD = "gift_card"
class IngredientUnitEnum(str, Enum):
    G ="g"
    LBS = "lbs", 
    C = "c", 
    OZ ="oz", 
    FL_OZ = "fl_oz", 
    L = "L", 
    PT ="pt", 
    QT ="qt"

class DrinkTypeEnum(str, Enum):
    COFFEE = "coffee"
    ESPRESSO = "espresso"
    LATTE = "latte"
    CAPPUCCINO = "cappuccino"
    MACCHIATO = "macchiato"
    AMERICANO = "americano"
    MOCHA = "mocha"
    CAFE_AU_LAIT = "cafe au lait"
    CAFE_AU_LAIT_2 = "cafe au lait"
    CORTADO = "cortado"
    AFFOGATO = "affogato"
    FLAT_WHITE = "flat white"
    MOCHA_LATTE = "mocha latte"
    RED_EYE = "red eye"
    BLACK_EYE = "black eye"
    LONG_BLACK = "long black"
    DOPPIO = "doppio"
    BREVE = "breve"
    VIENNA = "vienna"
    ICED_COFFEE = "iced coffee"
    ICED_LATTE = "iced latte"
    COLD_BREW = "cold brew"
    NITRO_COLD_BREW = "nitro cold brew"
    FRAPPE = "frappé"
    FRAPPE_2 = "frappe"
    HERBAL_TEA = "herbal tea"
    BLACK_TEA = "black tea"
    WHITE_TEA = "white tea"
    ROOIBOS_TEA = "rooibos tea"
    MATCHA_TEA = "matcha tea"
    OOLONG_TEA = "oolong tea"
    CHAI_TEA = "chai tea"
    GREEN_TEA = "green tea"
    SODA = "soda"
