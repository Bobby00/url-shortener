# URL Shortener & Async Fetch Service

A lightweight **FastAPI**-based HTTP service that shortens URLs, redirects to the original link, and performs asynchronous HTTP fetch requests.

---

## 🚀 Features

- **Shorten URLs** – Converts long URLs into short, unique links.  
- **Redirect** – Automatically redirects to the original URL (HTTP 307).  
- **Async Fetch** – Performs asynchronous HTTP GET requests and returns response data.  
- **SQLite Storage** – Persists shortened URLs locally.  
- **Fully Async & Fast** – Built with FastAPI + aiohttp for non-blocking I/O.

---

## 🧠 Endpoints

### 1️⃣ `POST /`
**Description:** Shortens the provided URL.  

**Request Body:**
```json
{
  "url": "https://example.com"
}
```

### Install dependancies
```bash
$ pip install -r requirements.txt
```

### Run the Service
```bash
$ uvicorn main:app --reload --host 127.0.0.1 --port 8080
```

## 🧰 Tech Stack
Python 3.10+
FastAPI – Web framework
SQLAlchemy – ORM
SQLite – Local database
aiohttp – Async HTTP client
Uvicorn – ASGI server

## ✅ Example Usage
### Create a short URL
```
$ curl -X POST http://127.0.0.1:8080/ -H "Content-Type: application/json" -d '{"url": "https://google.com"}'
```
### Redirect to the original
Visit the returned short URL in your browser.

## 👤 Author
Robert Edward
Senior Backend Developer
Focused on building clean, performant, and resilient backend systems.

## 🪪 License
This project is licensed under the MIT License.
