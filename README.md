<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1a2e,50:16213e,100:0f3460&height=220&section=header&text=Finance%20Dashboard%20Backend&fontSize=40&fontColor=e94560&animation=fadeIn&fontAlignY=38&desc=FastAPI%20%7C%20RBAC%20%7C%20In-Memory%20%7C%20Python%203.11%2B&descAlignY=58&descSize=16&descColor=a8b2d8" width="100%"/>

<br/>

[![Typing SVG](https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=16&pause=1000&color=e94560&center=true&vCenter=true&width=700&lines=Finance+Dashboard+REST+API;Dual-Header+Mock+RBAC+(X-User-Id+%2B+X-Role);FastAPI+%2B+Pydantic+v2+%2B+Python+3.11%2B;Pagination+%7C+Soft+Delete+%7C+Case-Insensitive+Filters)](https://git.io/typing-svg)

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-499848?style=for-the-badge&logo=gunicorn&logoColor=white)](https://www.uvicorn.org/)

<br/>

[![Auth](https://img.shields.io/badge/Auth-Dual--Header%20RBAC-blueviolet?style=flat-square)]()
[![Storage](https://img.shields.io/badge/Storage-In--Memory-orange?style=flat-square)]()
[![Soft Delete](https://img.shields.io/badge/Records-Soft%20Delete-red?style=flat-square)]()
[![Pagination](https://img.shields.io/badge/Records-Paginated-blue?style=flat-square)]()
[![Docs](https://img.shields.io/badge/Docs-Swagger%20UI-85EA2D?style=flat-square&logo=swagger&logoColor=black)](http://localhost:8000/docs)

</div>

---

## 📋 Table of Contents

- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup and Running](#setup-and-running)
- [Authentication and Seed Data](#authentication-and-seed-data)
- [RBAC Permission Matrix](#rbac-permission-matrix)
- [Full API Reference](#full-api-reference)
- [Request and Response Examples](#request-and-response-examples)
- [Validation and Error Handling](#validation-and-error-handling)
- [Assumptions](#assumptions)
- [Tradeoffs and Design Decisions](#tradeoffs-and-design-decisions)
- [In-Memory Store Limitations](#in-memory-store-limitations)

---

<a name="tech-stack"></a>
## 🛠️ Tech Stack

<div align="center">

<table>
  <tr>
    <td align="center" width="120">
      <a href="https://www.python.org/">
        <img src="https://skillicons.dev/icons?i=py" width="55" height="55" alt="Python"/>
        <br/><sub><b>Python 3.11+</b></sub>
      </a>
    </td>
    <td align="center" width="120">
      <a href="https://fastapi.tiangolo.com/">
        <img src="https://skillicons.dev/icons?i=fastapi" width="55" height="55" alt="FastAPI"/>
        <br/><sub><b>FastAPI</b></sub>
      </a>
    </td>
    <td align="center" width="120">
      <a href="https://docs.pydantic.dev/">
        <img src="https://cdn.simpleicons.org/pydantic/E92063" width="55" height="55" alt="Pydantic"/>
        <br/><sub><b>Pydantic v2</b></sub>
      </a>
    </td>
    <td align="center" width="120">
      <a href="https://www.uvicorn.org/">
        <img src="https://img.shields.io/badge/🦄-499848?style=for-the-badge" height="55" alt="Uvicorn"/>
        <br/><sub><b>Uvicorn</b></sub>
      </a>
    </td>
    <td align="center" width="120">
      <a href="http://localhost:8000/docs">
        <img src="https://img.shields.io/badge/-85EA2D?style=for-the-badge&logo=swagger&logoColor=black" height="55" alt="Swagger"/>
        <br/><sub><b>Swagger UI</b></sub>
      </a>
    </td>
    <td align="center" width="120">
      <a href="https://github.com/">
        <img src="https://skillicons.dev/icons?i=github" width="55" height="55" alt="GitHub"/>
        <br/><sub><b>GitHub</b></sub>
      </a>
    </td>
  </tr>
</table>

</div>

<br/>

| | Component | Technology | Purpose |
|---|---|---|---|
| 🐍 | Language | Python 3.11+ | Core programming language |
| ⚡ | Framework | FastAPI | Routing, dependency injection, auto Swagger docs |
| ✅ | Validation | Pydantic v2 | Model constraints, payload validation, extra field rejection |
| 🗄️ | Persistence | In-Memory Dict | Ephemeral store — resets on restart |
| 🚀 | Server | Uvicorn | ASGI server for running FastAPI |

---

<a name="project-structure"></a>
## 📁 Project Structure

```
finance-dashboard-backend/
│
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI app, router wiring, 400 handler
│   │
│   ├── models/
│   │   ├── __init__.py            # Flat exports + FinancialRecordCreate aliases
│   │   ├── common.py              # Role, UserStatus, RecordType enums
│   │   ├── user.py                # UserBase, UserCreate, UserUpdate, User
│   │   └── record.py              # FinancialRecord, RecordCreate, RecordUpdate
│   │
│   ├── routes/
│   │   ├── users.py               # User CRUD endpoints (Admin only)
│   │   ├── records.py             # Record endpoints with pagination + filtering
│   │   └── dashboard.py           # Dashboard endpoints (all roles)
│   │
│   ├── services/
│   │   ├── user_service.py        # User business logic + duplicate check
│   │   ├── record_service.py      # Record logic, soft delete, pagination
│   │   └── dashboard_service.py   # Aggregation, trends, category, recent
│   │
│   ├── middleware/
│   │   └── auth.py                # Dual-header RBAC, RoleGuard class
│   │
│   └── data/
│       └── store.py               # In-memory dicts, hardcoded seed UUIDs
│
├── main.py                        # Root uvicorn wrapper
├── requirements.txt
├── smoke_test.py                  # Integration tests (server must be running)
├── verify_fixes.py                # Model/store unit checks (server off)
├── verify_enhancements.py         # Enhancement unit checks (server off)
└── README.md
```

---

<a name="setup-and-running"></a>
## ⚙️ Setup and Running

### Prerequisites
- Python 3.11 or higher
- pip

### Installation

**1. Clone the repository**
```bash
git clone <repository_url>
cd finance-dashboard-backend
```

**2. Create and activate a virtual environment**

<details>
<summary>🪟 Windows</summary>

```cmd
python -m venv venv
venv\Scripts\Activate
```
</details>

<details>
<summary>🍎 macOS / 🐧 Linux</summary>

```bash
python3 -m venv venv
source venv/bin/activate
```
</details>

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Start the server**
```bash
python main.py
# OR
uvicorn app.main:app --reload
```

**5. Open Swagger UI**

Visit 👉 [http://localhost:8000/docs](http://localhost:8000/docs)

**6. Run tests**

```bash
# Unit checks — server must be OFF
python verify_fixes.py
python verify_enhancements.py

# Integration tests — server must be ON
python smoke_test.py
```

---

<a name="authentication-and-seed-data"></a>
## 🔐 Authentication and Seed Data

Authentication is mocked via two HTTP headers that must be sent together on every restricted request.

| Header | Value | Description |
|---|---|---|
| `X-User-Id` | uuid4 string | The caller's user ID — must exist in the store |
| `X-Role` | `admin` / `analyst` / `viewer` | The caller's claimed role — must match the store record |

The middleware enforces four rejection conditions in order:

1. Either header missing → `403`
2. User ID not found in store → `403`
3. User status is inactive → `403`
4. Claimed role does not match stored role → `403`

All four return `403`, never `401` or `422`.

### Pre-Seeded Users

Three users are loaded at startup with hardcoded UUIDs for predictable manual testing:

| Username | Role | Status | UUID |
|---|---|---|---|
| `admin_user` | `admin` | ✅ active | `f47ac10b-58cc-4372-a567-0e02b2c3d479` |
| `analyst_user` | `analyst` | ✅ active | `3d8182cb-2309-4089-a292-1fb8de595b16` |
| `viewer_user` | `viewer` | ✅ active | `26dbccfd-12b2-4d08-a53c-1b7774bed7ff` |

> Use these UUIDs directly in `X-User-Id` during development and testing.

---

<a name="rbac-permission-matrix"></a>
## 🛡️ RBAC Permission Matrix

| Endpoint Group | 👑 Admin | 🔍 Analyst | 👁️ Viewer |
|---|:---:|:---:|:---:|
| User CRUD | ✅ | ❌ | ❌ |
| Record Write | ✅ | ❌ | ❌ |
| Record Read | ✅ | ✅ | ❌ |
| Dashboard Summary | ✅ | ✅ | ✅ |

---

<a name="full-api-reference"></a>
## 📡 Full API Reference

### 🏥 Health

| Method | Path | Auth | Response |
|---|---|---|---|
| `GET` | `/` | None | `200` — service status message |

---

### 👤 Users
> **Access: Admin only**

| Method | Path | Response |
|---|---|---|
| `GET` | `/users/` | `200` — list of all users |
| `GET` | `/users/{user_id}` | `200` — single user \| `404` if not found |
| `POST` | `/users/` | `201` — created user \| `400` if username taken |
| `PATCH` | `/users/{user_id}` | `200` — updated user \| `404` if not found |
| `DELETE` | `/users/{user_id}` | `204` — empty body \| `404` if not found |

---

### 📊 Records
> **Write: Admin only | Read: Admin + Analyst**

| Method | Path | Response |
|---|---|---|
| `GET` | `/records/` | `200` — paginated and filtered list |
| `GET` | `/records/{record_id}` | `200` — single record \| `404` if not found or deleted |
| `POST` | `/records/` | `201` — created record |
| `PATCH` | `/records/{record_id}` | `200` — updated record \| `404` if not found |
| `DELETE` | `/records/{record_id}` | `204` — soft deleted \| `404` if not found or already deleted |

**Query parameters on `GET /records/`:**

| Parameter | Type | Default | Constraint | Description |
|---|---|---|---|---|
| `start_date` | `YYYY-MM-DD` | — | — | Include records on or after this date |
| `end_date` | `YYYY-MM-DD` | — | — | Include records on or before this date |
| `category` | `string` | — | Case-insensitive | Filter by category |
| `type` | `income` \| `expense` | — | — | Filter by record type |
| `skip` | `integer` | `0` | `>= 0` | Records to skip |
| `limit` | `integer` | `20` | `1–100` | Max records to return |

> Soft-deleted records are permanently excluded from all list and get operations.

---

### 📈 Dashboard
> **Access: Admin + Analyst + Viewer**

| Method | Path | Response |
|---|---|---|
| `GET` | `/dashboard/summary` | `200` — income, expense, net balance totals |
| `GET` | `/dashboard/categories` | `200` — per-category income, expense, and net |
| `GET` | `/dashboard/trends` | `200` — monthly totals sorted by `YYYY-MM` |
| `GET` | `/dashboard/recent` | `200` — latest 5 records by date descending |

---

<a name="request-and-response-examples"></a>
## 💡 Request and Response Examples

### Create a User

```bash
curl -X POST http://localhost:8000/users/ \
  -H "X-User-Id: f47ac10b-58cc-4372-a567-0e02b2c3d479" \
  -H "X-Role: admin" \
  -H "Content-Type: application/json" \
  -d '{"username": "new_viewer", "role": "viewer", "status": "active"}'
```

```json
{
  "username": "new_viewer",
  "role": "viewer",
  "status": "active",
  "id": "712424cb-897f-4e08-b2eb-cd5824c23a3e"
}
```

---

### Create a Financial Record

```bash
curl -X POST http://localhost:8000/records/ \
  -H "X-User-Id: f47ac10b-58cc-4372-a567-0e02b2c3d479" \
  -H "X-Role: admin" \
  -H "Content-Type: application/json" \
  -d '{"amount": 3000.0, "type": "income", "category": "Salary", "date": "2024-01-15", "notes": "January salary"}'
```

```json
{
  "amount": 3000.0,
  "type": "income",
  "category": "Salary",
  "date": "2024-01-15",
  "notes": "January salary",
  "id": "0a99c1b9-433d-48ef-bdde-30729867a26f",
  "is_deleted": false
}
```

---

### List Records with Pagination and Filter

```bash
curl -X GET "http://localhost:8000/records/?category=salary&type=income&skip=0&limit=5" \
  -H "X-User-Id: 3d8182cb-2309-4089-a292-1fb8de595b16" \
  -H "X-Role: analyst"
```

> Category filter is case-insensitive — `?category=salary` matches `Salary`, `SALARY`, etc.

---

### Soft Delete a Record

```bash
curl -X DELETE http://localhost:8000/records/0a99c1b9-433d-48ef-bdde-30729867a26f \
  -H "X-User-Id: f47ac10b-58cc-4372-a567-0e02b2c3d479" \
  -H "X-Role: admin"
```

Returns `204` with empty body. The record remains in the store with `is_deleted: true`
and is excluded from all subsequent list, get, and dashboard operations.

---

### Get Dashboard Summary

```bash
curl -X GET http://localhost:8000/dashboard/summary \
  -H "X-User-Id: 26dbccfd-12b2-4d08-a53c-1b7774bed7ff" \
  -H "X-Role: viewer"
```

```json
{
  "total_income": 4500.0,
  "total_expense": 0.0,
  "net_balance": 4500.0
}
```

---

### Get Category Totals

```bash
curl -X GET http://localhost:8000/dashboard/categories \
  -H "X-User-Id: 26dbccfd-12b2-4d08-a53c-1b7774bed7ff" \
  -H "X-Role: viewer"
```

```json
[
  {
    "category": "Salary",
    "income": 3000.0,
    "expense": 0.0,
    "net": 3000.0
  },
  {
    "category": "Freelance",
    "income": 1500.0,
    "expense": 0.0,
    "net": 1500.0
  }
]
```

---

### Get Monthly Trends

```bash
curl -X GET http://localhost:8000/dashboard/trends \
  -H "X-User-Id: 26dbccfd-12b2-4d08-a53c-1b7774bed7ff" \
  -H "X-Role: viewer"
```

```json
[
  { "month": "2024-01", "income": 3000.0, "expense": 0.0 },
  { "month": "2024-02", "income": 1500.0, "expense": 0.0 }
]
```

---

<a name="validation-and-error-handling"></a>
## ⚠️ Validation and Error Handling

All request payloads are validated by Pydantic v2 before any business logic runs.
FastAPI's default `422` response is overridden by a custom exception handler that returns `400`.

### Example — Short username

```bash
curl -X POST http://localhost:8000/users/ \
  -H "X-User-Id: f47ac10b-58cc-4372-a567-0e02b2c3d479" \
  -H "X-Role: admin" \
  -H "Content-Type: application/json" \
  -d '{"username": "a", "role": "admin"}'
```

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "username"],
      "msg": "String should have at least 3 characters",
      "input": "a"
    }
  ],
  "body": {"username": "a", "role": "admin"}
}
```

### Field Constraints

| Field | Rule |
|---|---|
| `amount` | Must be greater than `0` |
| `username` | Between `3` and `50` characters |
| `category` | Between `1` and `100` characters |
| `notes` | Optional, max `500` characters |
| `type` | Must be `income` or `expense` |
| `role` | Must be `admin`, `analyst`, or `viewer` |
| `status` | Must be `active` or `inactive` |
| `limit` | Between `1` and `100` |
| `skip` | Must be `0` or greater |

### HTTP Status Codes

| Code | Meaning |
|---|---|
| `200` | Successful read |
| `201` | Successful creation |
| `204` | Successful deletion — empty body |
| `400` | Validation failure, bad input, or duplicate username |
| `403` | Missing header, unknown user, inactive user, or role mismatch |
| `404` | Resource not found or soft-deleted |

---

<a name="assumptions"></a>
## 📌 Assumptions

1. **Dual-header auth** — Every restricted request must supply both `X-User-Id` and `X-Role`. A request with only one header is rejected with `403`.
2. **Role cross-check** — The middleware does not trust the `X-Role` header alone. It resolves the user from the store by ID, then verifies the claimed role matches the stored role. Spoofing the role header returns `403`.
3. **Immediate deactivation** — Setting a user's `status` to `inactive` blocks all subsequent requests from that user ID without a server restart.
4. **No persistence** — All data resets on server restart. Seed users are re-created at each startup.
5. **Hardcoded seed UUIDs** — Seed user IDs are fixed to make local development and testing predictable without needing to call `GET /users/` first.
6. **Soft delete on records** — `DELETE /records/{id}` marks the record `is_deleted: true` and excludes it from all operations. The record is not removed from the store.
7. **Case-insensitive category filter** — `?category=salary` matches records saved as `Salary`, `SALARY`, or any other casing.
8. **Pagination defaults** — `GET /records/` defaults to `skip=0, limit=20`. Maximum `limit` is `100`.
9. **Category totals include net** — Each category entry in `GET /dashboard/categories` returns `income`, `expense`, and a derived `net` value.
10. **Monthly trends sorted chronologically** — `GET /dashboard/trends` results are sorted ascending by `YYYY-MM`.
11. **Validation failures return `400`** — FastAPI's default `422` is overridden with a custom handler returning `400` with field-level error details.

---

<a name="tradeoffs-and-design-decisions"></a>
## ⚖️ Tradeoffs and Design Decisions

<details>
<summary><b>🔐 1. Dual-header auth vs single X-Role header</b></summary>
<br/>

**Chosen for:** Stronger identity verification. A single role header can be spoofed by anyone. Requiring a specific user ID that must exist in the store, be active, and match the claimed role adds a meaningful layer of validation even in a mock system.

**Tradeoff:** Every request requires both headers. Callers must know their user ID, which means looking it up from the seed data or a prior `GET /users/` call.

**To add real auth:** Replace the ID lookup with a JWT decode step in `auth.py`. Extract the user ID and role from the token claims and verify against the store. The `RoleGuard` dependency chain stays intact.

</details>

<details>
<summary><b>🗄️ 2. In-memory store vs real database</b></summary>
<br/>

**Chosen for:** Zero setup overhead — no database installation, migrations, or connection configuration required.

**Tradeoff:** Data does not persist across restarts, no concurrent write safety, not production-ready.

**To add persistence:** Replace the dict operations in `store.py` with SQLAlchemy session calls. The service layer requires minimal changes since all data access is already abstracted behind class methods.

</details>

<details>
<summary><b>🗑️ 3. Soft delete vs hard delete on records</b></summary>
<br/>

**Chosen for:** Audit trail preservation. Deleted records remain in the store with `is_deleted: true` and cannot be accidentally surfaced through the API, but they are available for inspection in the raw store.

**Tradeoff:** Soft-deleted records still consume memory. With a real database, a scheduled cleanup job or archive table would handle long-term retention.

</details>

<details>
<summary><b>📄 4. Pagination on record listing</b></summary>
<br/>

**Chosen for:** Prevents unbounded responses as the record count grows. `skip` and `limit` allow clients to request exactly the slice they need.

**Tradeoff:** In-memory store means all records are loaded into memory before slicing. Pagination reduces response size but not memory usage. A real database would push the pagination into the query layer with `OFFSET` and `LIMIT`.

</details>

<details>
<summary><b>📊 5. Static class methods vs module functions in services</b></summary>
<br/>

**Chosen for:** Namespacing and discoverability. `UserService.create()` is more explicit than a bare `create_user()` function, and groups all user-related operations together visually and in import paths.

**Tradeoff:** Static classes add a small amount of boilerplate compared to plain module functions. Neither approach is wrong — this was a deliberate style choice for clarity.

</details>

---

<a name="in-memory-store-limitations"></a>
## 🗄️ In-Memory Store Limitations

> ⚠️ This implementation is designed for local development and assignment evaluation only.

| Limitation | Detail |
|---|---|
| 🔄 No persistence | All data is lost on server restart — seed users are re-created |
| ⚡ No concurrent safety | Simultaneous writes to shared dicts can cause data corruption |
| 🚫 Not production-ready | Unsuitable for any multi-user or deployed environment |
| 🗑️ Soft deletes stay in memory | Deleted records accumulate — no cleanup mechanism |

**To migrate to a real database:**
- Add SQLAlchemy and a database URL to `requirements.txt` and a `.env` file
- Create `app/db/session.py` to manage the connection and session lifecycle
- Replace dict operations in `store.py` with SQLAlchemy ORM session calls
- The service layer requires minimal changes since data access is already abstracted behind class method calls
- Run Alembic migrations to generate the schema from the existing Pydantic models
- Move soft-deleted record cleanup to a scheduled background task

---

<div align="center">

Built with ⚡ FastAPI &nbsp;·&nbsp; 🐍 Python 3.11+ &nbsp;·&nbsp; ✅ Pydantic v2 &nbsp;·&nbsp; 🛡️ Dual-Header RBAC

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f3460,50:16213e,100:1a1a2e&height=120&section=footer" width="100%"/>

</div>