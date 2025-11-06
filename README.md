FastAPI Starter
================

This minimal starter contains a small FastAPI app with SQLAlchemy models and Alembic migration config. It's intended for teaching newcomers how to work on a team and implement small user stories. Developers should run a local Postgres instance (not provided here) and point the app at it.

Files provided to help local development:
- `.env.example` — copy to `.env` and edit `DATABASE_URL` if needed. The default points to localhost:5432.
- `scripts/run_dev.ps1` — PowerShell helper that creates `.env` from `.env.example` (if needed), runs `alembic upgrade head`, and starts the app with Uvicorn.

Quickstart
----------

1. Install Scoop

Run the following lines one at a time in Powershell:


```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
winget install --id=Python.Python.3.11 -e
```

2. Use Scoop to install pipx

Open a new git bash window and run:
```bash
scoop install pipx
```

and then:
```bash
pipx ensurepath
```

Once pipx is installed, close any bash windows and open a new one before trying to use it to install poetry.


3. Install Poetry using pipx

```bash
pipx install poetry
```
4. Use Poetry to install the virtual environment for this project:

For this one, make sure you open a bash to the project directory before you run the following:

```bash
poetry env use 3.11
poetry install
poetry env activate
```

5. Using PGAdmin, create a database named "expresso"

6. Create and run Alembic migrations:

```bash
poetry run alembic upgrade head
```

7. Run the app with Uvicorn:

```powershell
uvicorn app.main:app --reload
```


Endpoints
----------
8. Post a customer with Postman

Address:  localhost:8000/products
Body:
{
    "name": "Bob Ross"
}


Endpoints
---------

- POST /products - create a product <br>
payload: {
  "type": "Baked Good",
  "active": true,
  "name": "Blueberry Muffin",
  "vendor_id": 1,
  "purchasing_cost": 2.0,
  "mark_up_percentage": 50.0,
  "allergen_list": "milk, wheatz"
}

- POST/ drinks - create drinks
body: {
        "name": "Green Tea",
        "active": true,
        "description": "Green Tea",
        "ingredients": [
            {"id": 3, "amount": 200.0, "unit": "ml"},
            {"id": 5, "amount": 50.0, "unit": "ml"}
        ],
        "type": "Tea",
        "production_cost": 1.5,
        "mark_up_percentage": 100.0
    }

- POST/ vendors - create vendors
body: {
 "companyname": "American Bakery", 
  "addresses": [{
    "street": "Some St",
    "city": "Chicago", 
    "state": "IL", 
    "zip": "12345" 
  }],
  "contacts": [{
    "name": "Joe", 
    "email": "joe@mail.com", 
    "title": "manager", 
    "phone": "1234567890"
  }]
}

- POST/ Purchases - create purchase
body : {
 "companyname": "American Bakery", 
  "addresses": [{
    "street": "Some St",
    "city": "Chicago", 
    "state": "IL", 
    "zip": "12345" 
  }],
  "contacts": [{
    "name": "Joe", 
    "email": "joe@mail.com", 
    "title": "manager", 
    "phone": "1234567890"
  }]
}

- POST/ Customer - create customer
body: {
 "companyname": "American Bakery", 
  "addresses": [{
    "street": "Some St",
    "city": "Chicago", 
    "state": "IL", 
    "zip": "12345" 
  }],
  "contacts": [{
    "name": "Joe", 
    "email": "joe@mail.com", 
    "title": "manager", 
    "phone": "1234567890"
  }]
}

- POST/ Gift Cards - create gift card
{
  "code": "GIFT2025WEB",
  "purchase_date": "2025-10-30",
  "initial_balance": 100.0,
  "remaining_balance": 100.0,
  "active": true
}

-POST /ingredients - create ingredient
{
		"name": "Tomato",
		"active": true,
		"purchasing_cost": 1.25,
		"unit_amount": 100.0,
		"unit_of_measure": "grams",
		"allergens": null
	}

- POST /promos - create promo code
{
  "name": "Bob Ross",
  "description": "summer sale",
  "type": "Flat",
  "amount": 10,
  "start_date": "2001-01-01",
  "end_date": "2002-02-01"
}