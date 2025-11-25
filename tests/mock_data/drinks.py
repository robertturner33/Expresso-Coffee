valid_drinks = [
    {
        "name": "Classic Espresso",
        "description": "Rich and bold espresso shot",
        "type": "espresso",
        "production_cost": 0.50,
        "mark_up_percentage": 200.0,
    },
    {
        "name": "Vanilla Latte",
        "description": "Smooth latte with vanilla syrup",
        "type": "latte",
        "production_cost": 0.75,
        "mark_up_percentage": 150.0,
    },
    {
        "name": "Caramel Macchiato",
        "description": "Espresso with steamed milk and caramel drizzle",
        "type": "macchiato",
        "production_cost": 0.80,
        "mark_up_percentage": 175.0,
    },
    {
        "name": "Americano",
        "description": "Espresso diluted with hot water",
        "type": "americano",
        "production_cost": 0.60,
        "mark_up_percentage": 180.0,
    },
    {
        "name": "Mocha Delight",
        "description": "Chocolate and espresso with steamed milk",
        "type": "mocha",
        "production_cost": 0.90,
        "mark_up_percentage": 160.0,
    },
    {
        "name": "Cappuccino",
        "description": "Equal parts espresso, steamed milk, and foam",
        "type": "cappuccino",
        "production_cost": 0.70,
        "mark_up_percentage": 170.0,
    },
    {
        "name": "Café au Lait",
        "description": "Coffee with steamed milk",
        "type": "café au lait",
        "production_cost": 0.65,
        "mark_up_percentage": 155.0,
    },
    {
        "name": "Iced Coffee",
        "description": "Cold brew coffee over ice",
        "type": "coffee",
        "production_cost": 0.55,
        "mark_up_percentage": 190.0,
    },
]

drinks_invalid_fields = [
    {
        "name": 123,
        "description": "Invalid name type",
        "type": "coffee",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "My Drink name is more than 100 characters long and will exceed the maximum allowed length for this field " * 2,
        "description": "Name too long",
        "type": "espresso",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Invalid Type Drink",
        "description": "Testing invalid drink type",
        "type": "invalid_type",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Negative Cost Drink",
        "description": "Negative production cost",
        "type": "latte",
        "production_cost": -1.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "String Cost Drink",
        "description": "Production cost as string",
        "type": "mocha",
        "production_cost": "five dollars",
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Negative Markup Drink",
        "description": "Negative markup percentage",
        "type": "cappuccino",
        "production_cost": 0.75,
        "mark_up_percentage": -20.0,
    },
    {
        "name": "",
        "description": "Empty name field",
        "type": "americano",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Cost With Too Much Precision",
        "description": "Production cost with more than 2 decimal places",
        "type": "espresso",
        "production_cost": 1.12345,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Markup With Too Much Precision",
        "description": "Markup with more than 2 decimal places",
        "type": "latte",
        "production_cost": 0.50,
        "mark_up_percentage": 99.999,
    },
    {
        "name": "Empty Ingredients List",
        "description": "No ingredients provided",
        "type": "coffee",
        "ingredients": [],
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Invalid Ingredient Structure",
        "description": "Ingredients not in correct format",
        "type": "mocha",
        "ingredients": "not a list",
        "production_cost": 0.75,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Description Too Long",
        "description": "This description is way too long and exceeds the maximum allowed length of 200 characters for the description field and should trigger a validation error when attempting to create this drink item" * 2,
        "type": "cappuccino",
        "production_cost": 0.60,
        "mark_up_percentage": 100.0,
    },
]


drinks_missing_fields = [
    {
        "description": "Missing name field",
        "type": "coffee",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Missing Description",
        "type": "espresso",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Missing Type",
        "description": "No drink type specified",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Missing Ingredients",
        "description": "No ingredients list",
        "type": "latte",
        "production_cost": 0.50,
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Missing Production Cost",
        "description": "No production cost specified",
        "type": "mocha",
        "mark_up_percentage": 100.0,
    },
    {
        "name": "Missing Markup Percentage",
        "description": "No markup percentage specified",
        "type": "cappuccino",
        "production_cost": 0.75,
    },
    {
        "name": "Only Name and Description",
        "description": "Missing most fields",
    },
    {
        "name": "Null Production Cost",
        "description": "Production cost is null",
        "type": "americano",
        "production_cost": None,
        "mark_up_percentage": 100.0,
    },
]


def get_random_valid_drink() -> dict:
    """Returns a valid drink payload randomly selected from the valid_drinks list."""
    import random

    return random.choice(valid_drinks)



