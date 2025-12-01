valid_purchases = [
    {
        "products": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "cash"
    },
    {
        "products": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "debit"
    },
    {
        "products": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "credit"
    },
    {
        "products": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2, "quantity": 1 }
        ],
        "payment_method": "gift_card"
    }, 
]

purchases_invalid_fields = [
    {
        "products": [
            { "product_id": 1, "quantity": 2 },
        ],
        "payment_method": "VISA",
    },
    {
        "products": [],
        "payment_method": "debit",
    },
    {
        "products": [
            { "quantity": 1 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "product_id": 1 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "product_id": 1, "quantity": -1 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "product_id": 1, "quantity": 0 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "product_id": 1, "quantity": "two" },
        ],
        "payment_method": "debit",
    },
    {
        "payment_method": "credit",
    },
    {
        "products": [
            { "id": 1, "quantity": 2 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "product_id": 1, "quantity": -3 },
        ],
        "payment_method": "cash_app",
    },
]

purchases_missing_fields = [
    {
        "products": [
            { "product_id": 1, "quantity": 2 }
        ]
    },
    {
        "payment_method": "debit"
    },
    {
    },
    {
        "products": [
            { "quantity": 2 }
        ],
        "payment_method": "credit"
    },
    {
        "products": [
            { "product_id": 1 }
        ],
        "payment_method": "credit"
    },
    {
        "products": [
            { }
        ],
        "payment_method": "debit"
    },
    {
        "products": [
            { "product_id": 1, "quantity": 2 },
            { "product_id": 2 }      
        ],
        "payment_method": "credit"
    },
    {
        "products": [
            { "quantity": 3 },       
            { "product_id": 1 }      
        ],
        "payment_method": "debit"
    },

]
