import uuid
from datetime import date, timedelta

_test_id = str(uuid.uuid4())[:8].upper()

start_date_func = lambda: (date.today() + timedelta(1)).strftime("%m/%d/%Y")
end_date_func = lambda: (date.today() + timedelta(30)).strftime("%m/%d/%Y")
past_date_func = lambda: (date.today() - timedelta(30)).strftime("%m/%d/%Y")

valid_promo_codes = [
    {
        "name": f"BF{_test_id}1",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"SAVE{_test_id}2",
        "description": "Save 20 percent on all items",
        "type": "percent",
        "amount": 20.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 50.00,
    },
    {
        "name": f"FLAT{_test_id}3",
        "description": "Get $10 off your order",
        "type": "flat",
        "amount": 10.00,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 25.00,
    },
]

promo_codes_invalid_fields = [
    {
        "name": f"invalid{_test_id}1",  # Invalid: starts with lowercase
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"INVALID{_test_id}2",
        "description": "50 percent off site wide special that has a very long description exceeding the allowed length of seventy five characters!",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"INVALID{_test_id}3",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 0.05,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"INVALID{_test_id}4",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 0.00,
    },
    {
        "name": f"INVALID{_test_id}5",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": -10.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"INVALID{_test_id}6",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": past_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"INVALID{_test_id}7",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": past_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"INVALID{_test_id}8",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": end_date_func(),
        "end_date": start_date_func(),
        "minimum_purchase_amount": 100.00,
    },
]

promo_codes_missing_fields = [
    {
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"MISSING{_test_id}1",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"MISSING{_test_id}2",
        "description": "50 percent off site wide special",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"MISSING{_test_id}3",
        "description": "50 percent off site wide special",
        "type": "percent",
        "start_date": start_date_func(),
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"MISSING{_test_id}4",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "end_date": end_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"MISSING{_test_id}5",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "minimum_purchase_amount": 100.00,
    },
    {
        "name": f"MISSING{_test_id}6",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": start_date_func(),
        "end_date": end_date_func(),
    },
]
