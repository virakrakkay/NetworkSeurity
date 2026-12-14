# NA System

Docker Compose project with two Flutter web apps and two FastAPI services.

## Services

| Service   | URL                     | Description              |
| --------- | ----------------------- | ------------------------ |
| `admin`   | http://localhost:8001   | Flutter admin web app    |
| `client`  | http://localhost:8002   | Flutter client web app   |
| `api`     | http://localhost:8003   | FastAPI service (`server/api`) |
| `fastapi` | http://localhost:8004   | FastAPI service (`fastapi`)    |

API documentation is available at `/docs` and `/redoc`.

## Run

Start everything:

```powershell
docker compose up --build
```

Start only the FastAPI services:

```powershell
docker compose up --build api fastapi
```

## Endpoints

Both API services expose the same endpoints:

| Method | Path          | Description                          |
| ------ | ------------- | ------------------------------------ |
| GET    | `/`           | Returns `{"message": "Chanvireak"}`  |
| GET    | `/health`     | Health check                         |
| GET    | `/users`      | List all users                       |
| GET    | `/users/{id}` | Get one user                         |
| POST   | `/users`      | Create a user                        |
| POST   | `/message`    | Echo a message (default "Chanvireak") |

### Examples

```powershell
Invoke-RestMethod http://localhost:8004/
Invoke-RestMethod http://localhost:8004/users
Invoke-RestMethod http://localhost:8004/users -Method Post `
  -ContentType "application/json" `
  -Body '{"name": "Sokha", "role": "teacher"}'
```

```bash
curl http://localhost:8004/
curl -X POST http://localhost:8004/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Sokha", "role": "teacher"}'
```
