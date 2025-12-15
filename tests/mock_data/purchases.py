valid_purchases = [
    {
        "products": [
            { "id": 1, "quantity": 2 },
            { "id": 2, "quantity": 1 }
        ],
        "payment_method": "cash"
    },
    {
        "products": [
            { "id": 1, "quantity": 2 },
            { "id": 2, "quantity": 1 }
        ],
        "payment_method": "debit"
    },
    {
        "products": [
            { "id": 1, "quantity": 2 },
            { "id": 2, "quantity": 1 }
        ],
        "payment_method": "credit"
    },
    {
        "products": [
            { "id": 1, "quantity": 2 },
            { "id": 2, "quantity": 1 }
        ],
        "payment_method": "gift_card"
    }, 
]

purchases_invalid_fields = [
    {
        "products": [
            { "id": 1, "quantity": 2 },
        ],
        "payment_method": "VISA",
    },
    {
        "products": [
            { "quantity": 1 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "id": 1 },
        ],
        "payment_method": "debit",
    },
    {
        "products": [
            { "id": 1, "quantity": -1 },
        ],
        "payment_method": "debit",
    },
    {
        "drinks": [
            { "id": 1, "quantity": -1 },
        ],
        "payment_method": "credit",
    },
    {
        "drinks": [
            { "quantity": 2 },
        ],
        "payment_method": "cash",
    },
    {
        "drinks": [
            { "id": 1 },
        ],
        "payment_method": "cash",
    },
]

purchases_missing_fields = [
    {
        "products": [
            { "id": 1, "quantity": 2 }
        ]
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
            { "id": 1 }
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
            { "id": 1, "quantity": 2 },
            { "id": 2 }      
        ],
        "payment_method": "credit"
    },
    {
        "products": [
            { "quantity": 3 },       
            { "id": 1 }      
        ],
        "payment_method": "debit"
    },

]
