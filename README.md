# Address Book API (FastAPI)

A modular address book API built with FastAPI, SQLAlchemy, and SQLite.

## Features

- Create, read, update, and delete addresses.
- Validate request payloads using Pydantic schemas.
- Store address records in SQLite via SQLAlchemy ORM.
- Fetch addresses near specific coordinates within a distance (in km).
- Layered structure: router, service, CRUD, model, and schema.
- Business exceptions with centralized exception handling.

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Geopy

## Project Structure

```
project/                              # Project root directory
├── app/                              # Main application package
│   ├── api/                          # API composition layer
│   │   └── router.py                 # Registers versioned API routes
│   ├── core/                         # App-wide core settings/utilities
│   │   ├── config.py                 # Environment and app configuration
│   │   └── logging.py                # Logging setup
│   ├── db/                           # Database setup and constants
│   │   ├── base.py                   # SQLAlchemy declarative base
│   │   ├── constants.py              # DB-related constant values
│   │   └── session.py                # Engine/session creation and dependency
│   ├── exceptions/                   # Custom exceptions and handlers
│   │   ├── business.py               # Domain/business exception classes
│   │   └── handlers.py               # FastAPI exception handler mappings
│   ├── models/                       # ORM models
│   │   └── address.py                # Address table/model definition
│   ├── modules/                      # Feature modules
│   │   └── address/                  # Address feature implementation
│   │       ├── crud.py               # Direct database operations
│   │       ├── router.py             # Address API endpoints
│   │       ├── schema.py             # Pydantic request/response schemas
│   │       └── service.py            # Business logic/use-case layer
│   └── main.py                       # FastAPI app entrypoint
├── README.md                         # Project documentation
├── requirements.txt                  # Python dependencies
└── run.sh                            # Convenience script to run app
```

## Run the Application

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the API server:

```bash
uvicorn app.main:app --reload
```

4. Open Swagger UI:

`http://127.0.0.1:8000/docs`

## API Endpoints

- `POST /api/v1/addresses` - Create address
- `GET /api/v1/addresses` - List addresses
- `GET /api/v1/addresses/{address_id}` - Get one address
- `PUT /api/v1/addresses/{address_id}` - Update address
- `DELETE /api/v1/addresses/{address_id}` - Delete address
- `GET /api/v1/addresses/nearby?latitude=...&longitude=...&distance_km=...` - Nearby lookup
- `GET /` - Health check

## Optional Configuration

Environment variables can be provided using `.env`:

```
APP_NAME=Address Book API
APP_VERSION=1.0.0
DEBUG=false
DATABASE_URL=sqlite:///./address_book.db
API_HOST=127.0.0.1
API_PORT=8000
API_PREFIX=/api/v1
LOG_LEVEL=INFO
```

Note: this project is configured to use SQLite only (`DATABASE_URL` must start with `sqlite:///`).

