# Tax Calculation (NY) by "K" team

Full-stack admin app for NY sales-tax calculation on drone deliveries.

## Stack

- `backend`: FastAPI + SQLAlchemy async + PostgreSQL
- `frontend`: Next.js App Router + Tailwind + Axios
- JWT auth for admin endpoints
- CSV import + manual order create + list with filters/pagination

## Quick Start (Docker)

Run all services (`frontend`, `backend`, `postgres`) with one command:

```bash
docker compose up --build
```

No `cp .env.example -> .env` step is required for Docker start.
`docker-compose.yml` already contains the defaults needed for local review. But you can do it manually if you want to change credits etc.

After startup:

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- OpenAPI docs: `http://localhost:8000/docs`
- PostgreSQL: `localhost:5432` (`betterme` / `betterme` / `betterme`)

Default admin credentials:

- `admin@example.com`
- `password`

If you want to override defaults locally:

```bash
cp backend/.env.example backend/.env
cp frontend/.env.local.example frontend/.env.local
```

## Business Logic

For each order (`lat/lon/subtotal/timestamp`):

1. Validate coordinates, subtotal, and timestamp.
2. Resolve jurisdiction by nearest NY tax profile (`backend/app/tax_profiles.py`).
3. Build composite tax rate:
   - `composite_tax_rate = state_rate + county_rate + city_rate + sum(special_rates)`
4. Calculate:
   - `tax_amount = subtotal * composite_tax_rate`
   - `total_amount = subtotal + tax_amount`
5. Persist calculated data and jurisdiction metadata in PostgreSQL.

Returned order includes:

- `composite_tax_rate`, `tax_amount`, `total_amount`
- `breakdown` (`state_rate`, `county_rate`, `city_rate`, `special_rates`, `special_rates_total`)
- `jurisdictions` (bonus)

Compatibility fields for frontend (`compositeTaxRate`, `taxAmount`, etc.) are preserved.

## API

### `POST /auth/login`

Auth endpoint. Returns `accessToken`.

### `POST /orders`

Manual create endpoint (Bearer token required).

Accepts either:

- `latitude` / `longitude`
- or `lat` / `lon`

### `POST /orders/import`

CSV import endpoint (Bearer token required, multipart field: `file`).

CSV supports both header variants:

- `latitude`, `longitude`, `subtotal`, `timestamp`
- or `lat`, `lon`, `subtotal`, `timestamp`

### `GET /orders`

Paginated list endpoint with filters:

- `page`, `limit`
- `county`, `city`
- `from`, `to`
- `minTaxRate`, `maxTaxRate`

## Local Run Without Docker

### Backend

```bash
cd backend
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

### Frontend

```bash
cd frontend
cp .env.local.example .env.local
npm install
npm run dev
```

### PostgreSQL requirement

Backend expects PostgreSQL with `DATABASE_URL` in asyncpg format, e.g.:

`postgresql+asyncpg://betterme:betterme@localhost:5432/betterme`

## Notes

- Jurisdiction lookup is an offline nearest-profile approximation (test-task friendly).
- Coordinates outside NY bounds are rejected.
- Sample CSV is available at `BetterMe Test-Input.csv`.

## Credits

- [Andrei](https://t.me/wwenttyy) – full-stack & team lead of "K" team
- [Kostya](https://t.me/His_Majesty_Qin) – backend of "K" team
