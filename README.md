# Complaint Management System — Clean Architecture Demo

This project is a **Proof of Concept (PoC)** backend service for a multi-tenant Complaint Management System.  
It demonstrates clean architecture, domain-driven design, repository patterns, and a well-structured FastAPI application.

The focus of this project is **software engineering quality**, not UI design.  
It shows how I structure Python services for clarity, testability, and growth.

---

## 🚀 Features

### ✔ Clean, layered architecture  
`app/api` — HTTP endpoints (FastAPI)  
`app/application` — Use cases (business logic)  
`app/domain` — Entities, domain rules, repository interfaces  
`app/infrastructure` — SQLAlchemy repositories, DB setup, adapters  
`app/templates` — Simple demo UI  
`app/tests` — Unit + integration tests  

### ✔ Multi-tenancy  
Operations are isolated by `tenant_id`.

### ✔ Repository Pattern  
Domain defines interfaces → Infrastructure provides implementations.

### ✔ SQLAlchemy ORM  
Clean repository and model design.

### ✔ Jinja2 Templates  
Simple demo UI for submitting and viewing complaints.

### ✔ Automated Tests  
- Use-case tests  
- Repository tests  
- API integration tests  

---

## 🧱 Tech Stack

- Python 3.x  
- FastAPI  
- SQLAlchemy  
- Jinja2  
- Pytest  
- Uvicorn  

---

## 📂 Project Structure



---

## 🏃 Running the Project

### 1. Create virtual environment


### 2. Install dependencies


### 3. Start server


### 4. Open Swagger UI
Visit:


---

## 🧪 Running Tests



---

## 📌 Example Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tenants/{tenant_id}/complaints` | Submit a complaint |
| GET  | `/tenants/{tenant_id}/complaints` | List complaints |
| PUT | `/tenants/{tenant_id}/complaints/{id}/assign` | Assign complaint |
| PUT | `/tenants/{tenant_id}/complaints/{id}/status` | Update complaint status |

---

## 🎯 Purpose of This Project

This project demonstrates my approach to:

- building maintainable backend systems  
- designing clean, testable architectures  
- structuring code with proper separation of concerns  
- applying domain-driven thinking  
- writing clean Python code and automated tests  

This is part of my engineering portfolio.

---

## 👤 Author

**Rasty Jabar**  
Sheffield Hallam University
