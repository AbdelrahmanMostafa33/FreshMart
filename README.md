# FreshMart

FreshMart is a grocery shopping app built with Flutter and FastAPI, with a mobile shopping flow backed by a REST API and SQLite database.

## Features

- Browse, search, and filter grocery products.
- View product details and seller information.
- Add products to a cart, change quantities, and remove items.
- Place cash-on-delivery orders with stock checks.
- Create, edit, and remove vendor products.
- Explore customer shopping, vendor inventory, admin, and delivery interfaces.

## Tech stack

- **Mobile app:** Flutter and Dart
- **API:** FastAPI and Pydantic
- **Database:** SQLite with SQLAlchemy

## Project layout

```text
FreshMart/
├── backend/       # FastAPI app, database models, schemas, and routes
└── mobile/        # Flutter app for Android, iOS, web, and desktop
```

## Run locally

### 1. Start the API

Use Python 3.10 or newer.

```bash
cd backend
python -m venv venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source venv/bin/activate
```

Install dependencies and start the server:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Interactive API docs are at `http://127.0.0.1:8000/docs`. The app creates `backend/freshmart.db` and adds sample users and products when the relevant tables are empty.

### 2. Start the Flutter app

Use Flutter 3.50 or newer and Java 17 or newer for Android builds.

In another terminal:

```bash
cd mobile
flutter pub get
flutter run
```

The default API address is selected for the platform: Android emulator uses `10.0.2.2`; iOS simulator, web, and desktop use localhost. For a physical device, expose the API on your local network and pass your computer's LAN address:

```bash
cd backend
uvicorn main:app --host 0.0.0.0 --reload
```

```bash
cd mobile
flutter run --dart-define=API_BASE_URL=http://192.168.1.10:8000
```

Replace the sample address with your computer's address. Local HTTP is enabled for Android debug builds; use HTTPS for a deployed API.

## Accounts and scope

Customers can create an account and sign in with email and password. The API stores password hashes and returns the signed-in user's account details. Existing customer, vendor, admin, and delivery accounts are seeded when the database is empty; account creation is currently for customers.

The product catalog, customer cart, checkout, and vendor inventory screens use the API. Admin metrics and reports, user management, order administration, and delivery dashboards currently use sample content. Product, cart, and order endpoints do not yet enforce role-based access.

## API overview

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/products` | List products; optionally filter with `vendor_id` |
| `GET` | `/products/{id}` | Get product details |
| `POST` | `/products/add` | Create a product |
| `PUT` | `/products/{id}` | Update a product |
| `DELETE` | `/products/{id}` | Delete a product when it has no order history |
| `POST` | `/auth/register` | Create a customer account |
| `POST` | `/auth/login` | Verify credentials and return account details |
| `GET` | `/cart/{user_id}` | Get a user's cart and total |
| `POST` | `/cart/add` | Add an item to the cart |
| `PUT` | `/cart/update` | Change a cart item's quantity |
| `DELETE` | `/cart/remove/{item_id}` | Remove a cart item |
| `POST` | `/orders/checkout` | Place a cash-on-delivery order |

## Team resources

- [Detailed API reference](docs/api_endpoints.md)
- [Database schema diagram](docs/db_schema.png)
- [Postman API collection](docs/postman_collection.json)
- [FreshMart logo](docs/freshmart_logo.png)

## Notes

- Login and registration verify credentials; other API requests do not enforce role-based access.
- Payment is cash on delivery; no external payment provider is connected.
- The app is configured for local development and portfolio review.
