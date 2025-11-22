valid_customers = [
    {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john.doe@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 150.50,
    },
    {
        "first_name": "Jane",
        "last_name": "Smith",
        "email": "jane.smith@example.com",
        "phone_number": "(123) 456-7890",
        "lifetime_spent": 200.75,
    },
    {
        "first_name": "Mary-Jane",
        "last_name": "O'Brien",
        "email": "mary.jane@example.com",
        "phone_number": "123-456-7890",
        "lifetime_spent": 0.0,
    },
    {
        "first_name": "Alexander",
        "last_name": "Johnson",
        "email": "alex.j@example.com",
        "phone_number": "123.456.7890",
        "lifetime_spent": 500.00,
    },
]

customers_invalid_fields = [
    {
        "first_name": 123,
        "last_name": "invalid first_name type",
        "email": "john.doe@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 150.50,
    },
    {
        "first_name": "N" + "a" * 110,
        "last_name": "invalid first_name length",
        "email": "jane.smith@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 200.00,
    },
    {
        "first_name": "",
        "last_name": "first_name empty",
        "email": "invalid@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "123Invalid",
        "last_name": "invalid first_name start",
        "email": "test@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 50.00,
    },
    {
        "first_name": "Invalid@Char",
        "last_name": "invalid first_name char",
        "email": "invalid@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "invalid last_name type",
        "last_name": 456,
        "email": "john@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 75.00,
    },
    {
        "first_name": "invalid last_name empty",
        "last_name": "",
        "email": "jane@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 125.00,
    },
    {
        "first_name": "invalid email format",
        "last_name": "Test",
        "email": "invalid_email",
        "phone_number": "1234567890",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "invalid email empty",
        "last_name": "Test",
        "email": "",
        "phone_number": "1234567890",
        "lifetime_spent": 200.00,
    },
    {
        "first_name": "invalid phone_number format",
        "last_name": "Test",
        "email": "john@example.com",
        "phone_number": "invalid_phone",
        "lifetime_spent": 150.00,
    },
    {
        "first_name": "invalid phone_number incomplete",
        "last_name": "Test",
        "email": "jane@example.com",
        "phone_number": "123456",
        "lifetime_spent": 200.00,
    },
    {
        "first_name": "invalid lifetime_spent negative",
        "last_name": "Test",
        "email": "john@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": -50.00,
    },
    {
        "first_name": "invalid lifetime_spent type",
        "last_name": "Test",
        "email": "jane@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": "hundred dollars",
    },
    {
        "first_name": "invalid lifetime_spent precision",
        "last_name": "Test",
        "email": "john@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 100.123,
    },
]

customers_missing_fields = [
    {
        "last_name": "missing first_name",
        "email": "missing_first@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "missing last_name",
        "email": "missing_last@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "missing email",
        "last_name": "Test",
        "phone_number": "1234567890",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "missing phone_number",
        "last_name": "Test",
        "email": "missing_phone@example.com",
        "lifetime_spent": 100.00,
    },
    {
        "first_name": "missing lifetime_spent",
        "last_name": "Test",
        "email": "missing_lifetime@example.com",
        "phone_number": "1234567890",
    },
    {
        "first_name": "missing last_name email phone_number lifetime_spent",
    },
    {
        "last_name": "missing first_name",
        "email": "only_email@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 50.00,
    },
]


def get_random_valid_customer() -> dict:
    import random

    return random.choice(valid_customers)
