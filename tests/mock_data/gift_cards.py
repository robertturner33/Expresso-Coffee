valid_gift_cards = [
    {
        "code": "TEST-UPDT-ABCD-1234",
        "initial_balance": 50.00,
        "remaining_balance": 50.00,
    },
    {
        "code": "TEST-UPDT-WXYZ-5678",
        "initial_balance": 75.00,
        "remaining_balance": 75.00,
    },
    {
        "code": "TEST-UPDT-MNOP-9012",
        "initial_balance": 100.00,
        "remaining_balance": 100.00,
    },
]

gift_cards_invalid_fields = [
    {"code": "ABC-1234-ABCD-ABCD", "initial_balance": 10.00, "remaining_balance": 5.00},
    {
        "code": "AB$1-1234-ABCD-ABCD",
        "initial_balance": 20.00,
        "remaining_balance": 15.00,
    },
    {"code": "ABCD1234-ABCD-ABCD", "initial_balance": 25.00, "remaining_balance": 5.00},
    {
        "code": "WXYZ-9876-TUVW-QRST",
        "initial_balance": 12.34,
        "remaining_balance": 0.00,
    },
    {
        "code": "ABCD-EFGH-IJKL-MNOP",
        "initial_balance": -5.00,
        "remaining_balance": 3.00,
    },
    {"code": "QWER-ASDF-ZXCV-POIU", "initial_balance": 0.00, "remaining_balance": 0.00},
    {
        "code": "LMNO-PQRS-TUVW-XYZ1",
        "initial_balance": 25.00,
        "remaining_balance": -1.00,
    },
    {
        "code": "A1B2-C3D4-E5F6-G7H8",
        "initial_balance": 20.00,
        "remaining_balance": 1.234,
        "active": "yes",
    },
]

gift_cards_missing_fields = [
    {
        "initial_balance": 10.00,
        "remaining_balance": 5.00,
    },
    {
        "code": "MISS-FLD1-EFGH-5678",
        "remaining_balance": 5.00,
    },
    {
        "code": "MISS-FLD2-EFGH-5678",
        "initial_balance": 10.00,
    },
]


def generate_unique_gift_card():
    """Generate a gift card with a unique random code.
    
    Returns:
        dict: A gift card dictionary with a unique code in format TEST-XXXX-XXXX-1234
    """
    import random
    import string
    
    random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    return {
        "code": f"TEST-{random_suffix[:4]}-{random_suffix[4:8]}-1234",
        "initial_balance": 50.00,
        "remaining_balance": 50.00,
    }
