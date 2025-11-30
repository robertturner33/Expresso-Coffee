valid_ingredients = [
    {
        "name": "Espresso Beans",
        "purchasing_cost": 12.50,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Whole Milk",
        "purchasing_cost": 3.50,
        "unit_amount": 1.0,
        "unit_of_measure": "qt",
        "allergens": ["dairy"],
    },
    {
        "name": "Chocolate Syrup",
        "purchasing_cost": 5.00,
        "unit_amount": 16.0,
        "unit_of_measure": "fl_oz",
        "allergens": [],
    },
    {
        "name": "Vanilla Extract",
        "purchasing_cost": 8.00,
        "unit_amount": 4.0,
        "unit_of_measure": "fl_oz",
        "allergens": [],
    },
    {
        "name": "Caramel Sauce",
        "purchasing_cost": 6.50,
        "unit_amount": 12.0,
        "unit_of_measure": "fl_oz",
        "allergens": ["dairy"],
    },
    {
        "name": "Sugar",
        "purchasing_cost": 2.00,
        "unit_amount": 5.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Heavy Cream",
        "purchasing_cost": 4.50,
        "unit_amount": 1.0,
        "unit_of_measure": "pt",
        "allergens": ["dairy"],
    },
    {
        "name": "Almond Milk",
        "purchasing_cost": 4.00,
        "unit_amount": 1.0,
        "unit_of_measure": "qt",
        "allergens": ["nuts"],
    },
]

ingredients_invalid_fields = [
    {
        "name": 456,
        "purchasing_cost": 10.00,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "This ingredient name is way too long and exceeds the maximum allowed length of 100 characters for the name field" * 2,
        "purchasing_cost": 10.00,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "",
        "purchasing_cost": 10.00,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Negative Cost Ingredient",
        "purchasing_cost": -5.00,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "String Cost Ingredient",
        "purchasing_cost": "ten dollars",
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Negative Unit Amount",
        "purchasing_cost": 5.00,
        "unit_amount": -2.0,
        "unit_of_measure": "oz",
        "allergens": [],
    },
    {
        "name": "String Unit Amount",
        "purchasing_cost": 5.00,
        "unit_amount": "five",
        "unit_of_measure": "oz",
        "allergens": [],
    },
    {
        "name": "Invalid Unit Measure",
        "purchasing_cost": 5.00,
        "unit_amount": 1.0,
        "unit_of_measure": "invalid_unit",
        "allergens": [],
    },
    {
        "name": "Cost Too Much Precision",
        "purchasing_cost": 10.12345,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Unit Amount Too Much Precision",
        "purchasing_cost": 10.00,
        "unit_amount": 1.12345,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Invalid Allergen Type",
        "purchasing_cost": 5.00,
        "unit_amount": 1.0,
        "unit_of_measure": "oz",
        "allergens": "dairy",
    },
    {
        "name": "Non-String Allergen Element",
        "purchasing_cost": 5.00,
        "unit_amount": 1.0,
        "unit_of_measure": "oz",
        "allergens": ["dairy", 123, "nuts"],
    },
]


ingredients_missing_fields = [
    {
        "purchasing_cost": 10.00,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Missing Purchasing Cost",
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Missing Unit Amount",
        "purchasing_cost": 10.00,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Missing Unit Of Measure",
        "purchasing_cost": 10.00,
        "unit_amount": 1.0,
        "allergens": [],
    },
    {
        "name": "Only Name",
    },
    {
        "name": "Null Purchasing Cost",
        "purchasing_cost": None,
        "unit_amount": 1.0,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Null Unit Amount",
        "purchasing_cost": 10.00,
        "unit_amount": None,
        "unit_of_measure": "lbs",
        "allergens": [],
    },
    {
        "name": "Null Unit Of Measure",
        "purchasing_cost": 10.00,
        "unit_amount": 1.0,
        "unit_of_measure": None,
        "allergens": [],
    },
]


def get_random_valid_ingredient() -> dict:
    """Returns a valid ingredient payload randomly selected from the valid_ingredients list."""
    import random

    return random.choice(valid_ingredients)