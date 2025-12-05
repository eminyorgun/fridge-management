# Fridge Management API

A FastAPI-based REST API for managing fridges, freezers, and food items. Track your food inventory with categories, expiry dates, and storage locations.

## Features

- 🏠 **Fridge Management**: Create and manage multiple fridges
- ❄️ **Freezer Management**: Organize freezers within fridges
- 🍎 **Food Tracking**: Add, update, and delete food items
- 📦 **Food Categories**: Organize foods by type (beverage, produce, meat, condiments, fat, microwavable foods, bread, dairy, egg)
- 📅 **Expiry Tracking**: Optional expiry date tracking for food items
- 🔍 **Filtering**: Filter foods by fridge, freezer, or category
- 📊 **Interactive API Docs**: Built-in Swagger UI and ReDoc documentation

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database (can be easily switched to PostgreSQL/MySQL)
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI server

## Installation

### Prerequisites

- Python 3.9+ (tested with Python 3.13)
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

### Setup with uv (Recommended)

1. **Create virtual environment:**
   ```bash
   uv venv
   ```

2. **Activate virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   uv pip install -r requirements.txt
   ```

### Setup with pip

1. **Create virtual environment:**
   ```bash
   python -m venv .venv
   ```

2. **Activate virtual environment:**
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Server

### Option 1: Using run.py
```bash
python run.py
```

### Option 2: Using uvicorn directly
```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc

## Project Structure

```
fridge-management/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and endpoints
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic schemas for request/response
│   └── database.py      # Database configuration
├── requirements.txt     # Python dependencies
├── run.py              # Server startup script
└── README.md           # This file
```

## API Endpoints

### Fridge Endpoints

#### Create Fridge
```http
POST /fridges
Content-Type: application/json

{
  "name": "Kitchen Fridge",
  "location": "Kitchen"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "Kitchen Fridge",
  "location": "Kitchen",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

#### Get All Fridges
```http
GET /fridges?skip=0&limit=100
```

#### Get Fridge by ID
```http
GET /fridges/{fridge_id}
```

### Freezer Endpoints

#### Create Freezer
```http
POST /freezers
Content-Type: application/json

{
  "name": "Top Freezer",
  "fridge_id": 1
}
```

#### Get All Freezers
```http
GET /freezers?skip=0&limit=100
```

#### Get Freezer by ID
```http
GET /freezers/{freezer_id}
```

### Food Endpoints

#### Create Food Item
```http
POST /foods
Content-Type: application/json

{
  "name": "Milk",
  "category": "dairy",
  "quantity": 2,
  "expiry_date": "2024-01-20T00:00:00",
  "fridge_id": 1
}
```

**Food Categories:**
- `beverage`
- `produce`
- `meat`
- `condiments`
- `fat`
- `microwavable_foods`
- `bread`
- `dairy`
- `egg`

**Response:**
```json
{
  "id": 1,
  "name": "Milk",
  "category": "dairy",
  "quantity": 2,
  "expiry_date": "2024-01-20T00:00:00",
  "fridge_id": 1,
  "freezer_id": null,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

#### Get All Foods
```http
GET /foods?skip=0&limit=100&fridge_id=1&freezer_id=2&category=dairy
```

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)
- `fridge_id` (optional): Filter by fridge ID
- `freezer_id` (optional): Filter by freezer ID
- `category` (optional): Filter by food category

#### Get Food by ID
```http
GET /foods/{food_id}
```

#### Update Food Item
```http
PUT /foods/{food_id}
Content-Type: application/json

{
  "name": "Whole Milk",
  "quantity": 1,
  "expiry_date": "2024-01-25T00:00:00"
}
```

**Note:** All fields are optional in the update request. Only provided fields will be updated.

#### Delete Food Item
```http
DELETE /foods/{food_id}
```

**Response:** 204 No Content

## Example Usage

### Using curl

**Create a fridge:**
```bash
curl -X POST "http://localhost:8000/fridges" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Kitchen Fridge",
    "location": "Kitchen"
  }'
```

**Add food to fridge:**
```bash
curl -X POST "http://localhost:8000/foods" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Apples",
    "category": "produce",
    "quantity": 5,
    "fridge_id": 1
  }'
```

**Get all dairy products:**
```bash
curl "http://localhost:8000/foods?category=dairy"
```

**Update food quantity:**
```bash
curl -X PUT "http://localhost:8000/foods/1" \
  -H "Content-Type: application/json" \
  -d '{
    "quantity": 3
  }'
```

**Delete food:**
```bash
curl -X DELETE "http://localhost:8000/foods/1"
```

### Using Python requests

```python
import requests

BASE_URL = "http://localhost:8000"

# Create a fridge
fridge = requests.post(
    f"{BASE_URL}/fridges",
    json={"name": "Kitchen Fridge", "location": "Kitchen"}
).json()
print(f"Created fridge: {fridge}")

# Add food to fridge
food = requests.post(
    f"{BASE_URL}/foods",
    json={
        "name": "Milk",
        "category": "dairy",
        "quantity": 2,
        "fridge_id": fridge["id"]
    }
).json()
print(f"Added food: {food}")

# Get all foods in fridge
foods = requests.get(
    f"{BASE_URL}/foods",
    params={"fridge_id": fridge["id"]}
).json()
print(f"Foods in fridge: {foods}")

# Update food
updated = requests.put(
    f"{BASE_URL}/foods/{food['id']}",
    json={"quantity": 1}
).json()
print(f"Updated food: {updated}")

# Delete food
requests.delete(f"{BASE_URL}/foods/{food['id']}")
print("Food deleted")
```

## Database

The application uses SQLite by default, which creates a `fridge_management.db` file in the project root. The database is automatically initialized when the server starts.

To use a different database (PostgreSQL, MySQL, etc.), update the `SQLALCHEMY_DATABASE_URL` in `app/database.py`:

```python
# PostgreSQL example
SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/fridge_management"

# MySQL example
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://user:password@localhost/fridge_management"
```

## Validation Rules

- Food items must be placed in either a fridge or freezer (not both, and at least one)
- Fridge and freezer IDs must exist before adding food items
- Food quantity must be at least 1
- Food category must be one of the predefined categories

## Error Handling

The API returns appropriate HTTP status codes:
- `200 OK` - Successful GET/PUT request
- `201 Created` - Successful POST request
- `204 No Content` - Successful DELETE request
- `400 Bad Request` - Invalid request data
- `404 Not Found` - Resource not found

## Development

### Running in Development Mode

The server runs with auto-reload enabled by default when using `run.py` or `uvicorn --reload`, so changes to the code will automatically restart the server.

### Testing

You can test the API using:
- The interactive Swagger UI at http://localhost:8000/docs
- curl commands
- Python requests library
- Postman or any HTTP client

## License

This project is open source and available for personal and commercial use.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

