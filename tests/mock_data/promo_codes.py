import uuid
from datetime import date, timedelta

_test_id = str(uuid.uuid4())[:8].upper()

_today = date.today()
_future_start_1 = (_today + timedelta(days=1)).strftime("%m/%d/%Y")
_future_end_1 = (_today + timedelta(days=3)).strftime("%m/%d/%Y")
_future_start_2 = (_today + timedelta(days=5)).strftime("%m/%d/%Y")
_future_end_2 = (_today + timedelta(days=35)).strftime("%m/%d/%Y")
_future_start_3 = (_today + timedelta(days=2)).strftime("%m/%d/%Y")
_future_end_3 = (_today + timedelta(days=20)).strftime("%m/%d/%Y")

valid_promo_codes = [
    {
        "name": f"BF{_test_id}1",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"SAVE{_test_id}2",
        "description": "Save 20 percent on all items",
        "type": "percent",
        "amount": 20.0,
        "start_date": _future_start_2,
        "end_date": _future_end_2,
        "minimum_purchase_amount": 50.00,
    },
    {
        "name": f"FLAT{_test_id}3",
        "description": "Get $10 off your order",
        "type": "flat",
        "amount": 10.00,
        "start_date": _future_start_3,
        "end_date": _future_end_3,
        "minimum_purchase_amount": 25.00,
    },
]

promo_codes_invalid_fields = [
    {
        "name": "bLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special that has a very long description exceeding the allowed length of seventy five characters!",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 0.05,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 0.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": -10.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_end_1,
        "end_date": _future_start_1,
        "minimum_purchase_amount": 100.00,
    },
]

promo_codes_for_get_tests = [
    {
        "name": "GETTEST001UNIQUE",
        "description": "Unique promo for GET by name test",
        "type": "percent",
        "amount": 15.0,
        "start_date": _future_start_1,
        "end_date": _future_end_2,
        "minimum_purchase_amount": 50.00,
    },
    {
        "name": "GETTEST002UNIQUE",
        "description": "Unique promo for GET by ID test",
        "type": "flat",
        "amount": 5.00,
        "start_date": _future_start_3,
        "end_date": _future_end_3,
        "minimum_purchase_amount": 30.00,
    },
]

promo_codes_missing_fields = [
    {
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "type": "percent",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "amount": 50.0,
        "start_date": _future_start_1,
        "end_date": _future_end_1,
        "minimum_purchase_amount": 100.00,
    },
]
