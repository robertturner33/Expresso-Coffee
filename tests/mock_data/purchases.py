valid_purchases = [
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "cash"
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "debit"
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "credit"
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "gift_card"
    }, 
]

purchases_invalid_fields = [
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 },
        ],
        "payment_method": "VISA",
    },
    {
        "product_list": [],
        "payment_method": "debit",
    },
    {
        "product_list": [
            { "quantity": 1 },
        ],
        "payment_method": "debit",
    },
    {
        "product_list": [
            { "product_id": 1 },
        ],
        "payment_method": "debit",
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": -1 },
        ],
        "payment_method": "debit",
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": 0 },
        ],
        "payment_method": "debit",
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": "two" },
        ],
        "payment_method": "debit",
    },
    {
        "payment_method": "credit",
    },
    {
        "product_list": [
            { "id": 1, "quantity": 2 },
        ],
        "payment_method": "debit",
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": -3 },
        ],
        "payment_method": "cash_app",
    },
]

purchases_missing_fields = purchases_missing_fields = [
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 }
        ]
    },
    {
        "payment_method": "debit"
    },
    {
    },
    {
        "product_list": [
            { "quantity": 2 }
        ],
        "payment_method": "credit"
    },
    {
        "product_list": [
            { "product_id": 1 }
        ],
        "payment_method": "credit"
    },
    {
        "product_list": [
            { }
        ],
        "payment_method": "debit"
    },
    {
        "product_list": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2 }      # missing quantity
        ],
        "payment_method": "credit"
    },
    {
        "product_list": [
            { "quantity": 3 },       # missing product_id
            { "product_id": 1 }      # missing quantity
        ],
        "payment_method": "debit"
    },

]
