# NA System

Docker Compose project with Flutter web apps, a FastAPI service backed by MongoDB, an Express API, PostgreSQL, and MongoDB.

## Services

| Service      | URL / Port                      | Description                  |
| ------------ | ------------------------------- | ---------------------------- |
| `admin`      | http://localhost:8001           | Flutter admin web app        |
| `client`     | http://localhost:8002           | Flutter client web app       |
| `postgresql` | localhost:5432                  | PostgreSQL database          |
| `mongodb`    | localhost:27017                 | MongoDB database             |
| `fastapi`    | http://localhost:8005/docs      | FastAPI service (MongoDB)    |
| `express`    | http://localhost:7000           | Express API                  |

Copy `.env.example` to `.env` if you want to change the default credentials:

```powershell
Copy-Item .env.example .env
```

## Run

Start everything:

```powershell
docker compose up --build
```

Start only the APIs:

```powershell
docker compose up --build fastapi express
```

## FastAPI endpoints

| Method | Path              | Description                         |
| ------ | ----------------- | ----------------------------------- |
| GET    | `/`               | `{"message": "Chanvireak"}`         |
| GET    | `/health`         | Health and database status          |
| GET    | `/users`          | List users                          |
| GET    | `/users/{id}`     | Get one user                        |
| POST   | `/users`          | Create a user                       |
| PUT    | `/users/{id}`     | Update a user                       |
| DELETE | `/users/{id}`     | Delete a user                       |

Passwords are stored in MongoDB but are never returned by the API.

### Examples

```powershell
Invoke-RestMethod http://localhost:8005/
Invoke-RestMethod http://localhost:8005/users
Invoke-RestMethod http://localhost:8005/users -Method Post `
  -ContentType "application/json" `
  -Body '{"username": "chanvireak", "password": "secret"}'
```

```bash
curl http://localhost:8005/
curl -X POST http://localhost:8005/users \
  -H "Content-Type: application/json" \
  -d '{"username": "chanvireak", "password": "secret"}'
```

## Express endpoints

- `GET /` → `{"message": "Chanvireak"}`
- `GET /health` → `{"status": "ok"}`
