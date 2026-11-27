# FastAPI Rate Limiter

A simple API Rate Limiting Service built with **Python** and **FastAPI**.

This project demonstrates OOP concepts, especially Interfaces, Dependency Injection, and Polymorphism.

## Features

- Fixed Window rate-limiting algorithm.
- Sliding Window rate-limiting algorithm.
- Uses an interface for both algorithms.
- Uses Dependency Injection to select an algorithm.
- Supports multiple clients.
- Returns HTTP 429 when the request limit is exceeded.
- Uses in-memory storage.

## Project Structure

```text
api-rate-limiter/
│
├── app/
│   ├── interfaces/
│   │   └── rate_limit_strategy.py
│   ├── implementations/
│   │   ├── fixed_window.py
│   │   └── sliding_window.py
│   ├── services/
│   │   └── rate_limit_service.py
│   ├── models/
│   │   └── rate_limit_result.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/fastapi-rate-limiter.git

cd fastapi-rate-limiter
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment (Windows)**

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the server**

```bash
uvicorn app.main:app --reload
```

API URL: `http://127.0.0.1:8000`

API Documentation: `http://127.0.0.1:8000/docs`

## API Endpoints

Default limit: **5 requests per 60 seconds**.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/api/fixed` | Fixed Window |
| GET | `/api/sliding` | Sliding Window |

Clients are identified using the `X-Client-ID` header.

## Testing

```bash
curl -i -H "X-Client-ID: user-123" http://127.0.0.1:8000/api/fixed
```

After reaching the request limit, the API returns:

```text
429 Too Many Requests
```

## Storage

Uses Python dictionaries and lists to store request history in memory. Data is cleared when the application restarts.

## License

MIT