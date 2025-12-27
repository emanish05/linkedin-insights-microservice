# LinkedIn Insights Microservice

A **production-style backend service** built with **FastAPI** that fetches, stores, and serves structured insights for LinkedIn company pages using a **DB-first scraping architecture**.

This project demonstrates **real-world backend engineering practices** including safe scraping, pagination, filtering, API design, and Postman-based testing.

---

## 🚀 Features

* 🔍 Fetch LinkedIn company insights by Page Slug
* 🧠 **DB-first logic** (scrape only if data not present)
* 🔁 Retry-safe scraping with scrape status tracking
* 📊 Advanced filtering & search APIs
* 📄 Pagination support (limit & offset)
* 🧪 Postman collection included for API testing
* 🔐 Secure configuration using `.env`

---

## 🏗️ Architecture Overview

```
Client (Browser / Postman)
        │
        ▼
FastAPI Routes (API Layer)
        │
        ▼
Service Layer (DB-first Logic)
        │
        ├── Data found → Return from DB
        │
        └── Data missing → Scrape LinkedIn → Store → Return
        │
        ▼
PostgreSQL / MySQL Database
```

---

## 📌 Scrape Status Handling

Each page stores a `scrape_status` to track scraping health:

* `SUCCESS` → All important fields scraped
* `PARTIAL` → Page loaded, some fields missing
* `FAILED` → Page exists, scraping failed
* `BLOCKED` → LinkedIn blocked request / captcha

This makes the system **robust and interview-ready**.

---

## 📡 API Endpoints

### 1️⃣ Get Page by Slug

```
GET /api/pages/{page_slug}
```

Example:

```
GET /api/pages/infosys
```

---

### 2️⃣ List Pages with Filters & Pagination

```
GET /api/pages
```

Supported query parameters:

* `industry`
* `name` (partial match)
* `min_followers`
* `max_followers`
* `limit` (default: 10)
* `offset` (default: 0)

Example requests:

```
/api/pages?industry=IT Services
/api/pages?name=info
/api/pages?min_followers=1000000&max_followers=5000000
/api/pages?limit=5&offset=0
```

---

## 🧪 API Testing (Postman)

A Postman collection is included with this project.

📁 Location:

```
postman/linkedin-insights.postman_collection.json
```

### How to use:

1. Open Postman
2. Import the collection
3. Start the server:

   ```bash
   uvicorn app.main:app --reload
   ```
4. Test APIs directly from Postman

---

## ⚙️ Tech Stack

* **Backend**: FastAPI
* **ORM**: SQLAlchemy
* **Database**: PostgreSQL / MySQL
* **Scraping**: Playwright / Requests
* **Testing**: Postman
* **Language**: Python 3.10+

---

## 🔐 Environment Configuration

All sensitive data is managed using environment variables.

Create a `.env` file:

```
DATABASE_URL=your_database_url_here
```

⚠️ `.env` is ignored via `.gitignore` and never committed.

---

## ▶️ Running the Project

```bash
# create virtual environment
python -m venv venv

# activate venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# install dependencies
pip install -r requirements.txt

# run server
uvicorn app.main:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

---

## 📈 Why This Project Stands Out

* Real-world backend architecture
* Clean separation of concerns
* Safe scraping strategy
* Pagination & filtering (industry standard)
* Postman-based API validation

This project is **designed to impress recruiters and interviewers**.

---

## 👤 Author

**Manish Shreyan**

Backend & API Development Enthusiast
