# FreshMart API reference

Base URL for local development: `http://127.0.0.1:8000`

The interactive OpenAPI page is available at `/docs` while the backend is running. Requests and responses use JSON. Login and registration verify credentials. Other API routes do not enforce role-based authorization; IDs in examples refer to seed data in a fresh database and can differ in an existing database.

## Health

### `GET /`

Returns a short status message when the API is running.

```json
{"message":"FreshMart API is running"}
```

## Accounts

### `POST /auth/register`

Creates a customer account. The email must be valid and unique, and the password must contain at least 8 characters. The response contains account details and never returns the password.

```json
{
  "name": "Alex Morgan",
  "email": "alex@example.com",
  "password": "strong-password",
  "phone": "01012345678",
  "address": "Cairo, Egypt"
}
```

Returns `409` if the email is already registered and `422` if the request is invalid.

### `POST /auth/login`

Checks an email and password and returns the matching account details.

```json
{
  "email": "alex@example.com",
  "password": "strong-password"
}
```

Returns `401` when the email or password is incorrect. Existing account roles are returned so the mobile app can open the matching area.

## Products

### `GET /products`

Returns the product catalog. Optionally pass `vendor_id` to filter by vendor.

```text
GET /products?vendor_id=2
```

Each product includes `id`, `name`, `description`, `price`, `stock`, `category`, `image_url`, `vendor_id`, and `vendor_name`.

### `GET /products/{product_id}`

Returns one product. Returns `404` if the product does not exist.

### `POST /products/add`

Creates a product and returns it with status `201`. `name` is required (1–200 characters), `price` must be greater than zero, and `stock` must be zero or greater. `vendor_id` is optional; when supplied, it must identify a user with the `vendor` role.

```json
{
  "name": "Fresh Red Apples",
  "description": "Crisp apples from local farms",
  "price": 3.49,
  "stock": 80,
  "category": "Fruits",
  "image_url": "https://example.com/apples.jpg",
  "vendor_id": 2
}
```

### `PUT /products/{product_id}`

Updates only the supplied fields. It uses the same field constraints as product creation. Returns `404` if the product does not exist.

```json
{"price": 3.79, "stock": 75}
```

### `DELETE /products/{product_id}`

Deletes a product if no order item references it. Returns `404` for an unknown product and `409` if the product is part of order history.

## Cart

### `GET /cart/{user_id}`

Returns a user's cart, available product stock, item subtotals, and cart total. Returns `404` if the user does not exist.

### `POST /cart/add`

Adds a product to a user's cart. If the same product is already present, its quantity is increased.

```json
{"user_id": 1, "product_id": 1, "quantity": 2}
```

Returns `404` if the user or product does not exist, and `409` if the requested quantity exceeds current stock.

### `PUT /cart/update`

Sets the quantity for an existing cart item.

```json
{"cart_item_id": 1, "quantity": 3}
```

Returns `404` if the cart item or product does not exist, and `409` if the quantity exceeds available stock.

### `DELETE /cart/remove/{item_id}`

Removes a cart item. Returns `404` if the item does not exist.

## Checkout

### `POST /orders/checkout`

Creates a cash-on-delivery order from the user's current cart, records order items, reduces product stock, and clears the cart. The address must contain 5–500 characters. `payment_method` currently accepts only `COD`.

```json
{
  "user_id": 1,
  "shipping_address": "12 Example Street, Cairo",
  "payment_method": "COD"
}
```

Returns the created order and its items. Returns `404` if the user does not exist, or `409` if the cart is empty, a cart product is missing, or a product has insufficient stock.

## Common errors

| Status | Meaning |
| --- | --- |
| `401` | The email or password is incorrect. |
| `404` | Requested user, product, or cart item was not found. |
| `409` | Email already exists, stock conflict, empty cart, or a product cannot be deleted because it has order history. |
| `422` | Request validation failed, or a supplied vendor ID does not identify a vendor. |

## Scope

The API covers account registration and sign-in, product catalog operations, cart operations, and checkout. Admin reporting and management, and delivery screens, currently use sample content. Product, cart, and order endpoints still accept user IDs from the client and do not enforce role-based access.
