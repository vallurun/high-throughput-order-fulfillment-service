# High-Throughput Order Fulfillment Service

Low-latency Flask API for grocery order placement, routing, and tracking.
Local version uses in-memory storage; replace with PostgreSQL/Redis in production.

## Endpoints
- `GET /health` → service status
- `POST /orders` → create an order
- `GET /orders/{id}` → fetch order
- `PUT /orders/{id}` → update status/route

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
# curl -XPOST localhost:5000/orders -H "Content-Type: application/json" -d "{"items":["APPLE-001"],"route":"FC-LAX"}"
```

## Docker
```bash
docker build -t order-service .
docker run -p 5000:5000 order-service
```

## Docker Compose
```bash
docker compose up --build
```

## Next Steps
- Swap in PostgreSQL (SQLAlchemy) and Redis cache
- Add auth, rate limiting, and request idempotency
- Implement blue-green deploy strategy (two target groups + ALB)
