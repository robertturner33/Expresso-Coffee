from app.utils.date_time import date, format_date_as_string


valid_gift_cards = [
    {
        "code": "GIFT-2023-ABCD-1234",
        "initial_balance": 50.00,
        "remaining_balance": 50.00,
    },
    {
        "code": "PROM-2024-WXYZ-5678",
        "initial_balance": 75.00,
        "remaining_balance": 75.00,
    },
    {
        "code": "SALE-2025-MNOP-9012",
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
        "code": "ABCD-1234-EFGH-5678",
        "remaining_balance": 5.00,
    },
    {
        "code": "ABCD-1234-EFGH-5678",
        "initial_balance": 10.00,
    },
]
