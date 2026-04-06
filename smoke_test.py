import requests

BASE_URL = "http://localhost:8000"

ADMIN_ID = "f47ac10b-58cc-4372-a567-0e02b2c3d479"
ANALYST_ID = "3d8182cb-2309-4089-a292-1fb8de595b16"
VIEWER_ID = "26dbccfd-12b2-4d08-a53c-1b7774bed7ff"

ADMIN_HEADERS = {"X-User-Id": ADMIN_ID, "X-Role": "admin"}
ANALYST_HEADERS = {"X-User-Id": ANALYST_ID, "X-Role": "analyst"}
VIEWER_HEADERS = {"X-User-Id": VIEWER_ID, "X-Role": "viewer"}

def check(label: str, actual: int, expected: int):
    status = "✅" if actual == expected else "❌"
    print(f"{status} {label}: got {actual}, expected {expected}")
    if actual != expected:
        raise AssertionError(f"FAILED: {label}")

def run_tests():
    print("=" * 60)
    print("SMOKE TESTS")
    print("=" * 60)

    # --- Validation ---
    print("\n[Validation]")
    res = requests.post(f"{BASE_URL}/users/", headers=ADMIN_HEADERS,
        json={"username": "a", "role": "admin", "status": "active"})
    check("Short username returns 400", res.status_code, 400)

    # --- RBAC ---
    print("\n[RBAC]")
    res = requests.get(f"{BASE_URL}/users/", headers=VIEWER_HEADERS)
    check("Viewer blocked from /users/", res.status_code, 403)

    res = requests.get(f"{BASE_URL}/records/", headers=VIEWER_HEADERS)
    check("Viewer blocked from /records/", res.status_code, 403)

    # --- User CRUD ---
    print("\n[User CRUD]")
    res = requests.get(f"{BASE_URL}/users/", headers=ADMIN_HEADERS)
    check("Admin lists users", res.status_code, 200)
    assert len(res.json()) == 3, f"Expected 3 seed users, got {len(res.json())}"
    print("✅ Seed users count = 3")

    res = requests.post(f"{BASE_URL}/users/", headers=ADMIN_HEADERS,
        json={"username": "new_analyst", "role": "analyst", "status": "active"})
    check("Admin creates user", res.status_code, 201)
    new_user_id = res.json()["id"]

    # Duplicate username
    res = requests.post(f"{BASE_URL}/users/", headers=ADMIN_HEADERS,
        json={"username": "new_analyst", "role": "viewer", "status": "active"})
    check("Duplicate username returns 400", res.status_code, 400)

    # Delete new user
    res = requests.delete(f"{BASE_URL}/users/{new_user_id}", headers=ADMIN_HEADERS)
    check("Admin deletes user", res.status_code, 204)

    res = requests.get(f"{BASE_URL}/users/{new_user_id}", headers=ADMIN_HEADERS)
    check("Deleted user returns 404", res.status_code, 404)

    # --- Record CRUD ---
    print("\n[Record CRUD]")
    res = requests.post(f"{BASE_URL}/records/", headers=ADMIN_HEADERS,
        json={"amount": 3000.0, "type": "income", "category": "Salary",
              "date": "2024-01-15", "notes": "January salary"})
    check("Admin creates income record", res.status_code, 201)
    record1_id = res.json()["id"]

    res = requests.post(f"{BASE_URL}/records/", headers=ADMIN_HEADERS,
        json={"amount": 500.0, "type": "expense", "category": "Rent",
              "date": "2024-01-20"})
    check("Admin creates expense record", res.status_code, 201)
    record2_id = res.json()["id"]

    res = requests.post(f"{BASE_URL}/records/", headers=ADMIN_HEADERS,
        json={"amount": 1500.0, "type": "income", "category": "Freelance",
              "date": "2024-02-10"})
    check("Admin creates second income record", res.status_code, 201)
    record3_id = res.json()["id"]

    res = requests.get(f"{BASE_URL}/records/", headers=ANALYST_HEADERS)
    check("Analyst reads all records", res.status_code, 200)
    assert len(res.json()) == 3, f"Expected 3 records, got {len(res.json())}"
    print("✅ All 3 records returned")

    # --- Pagination ---
    print("\n[Pagination]")
    res = requests.get(f"{BASE_URL}/records/?limit=1", headers=ANALYST_HEADERS)
    check("limit=1 returns 1 record", res.status_code, 200)
    assert len(res.json()) == 1
    print("✅ limit=1 respected")

    res = requests.get(f"{BASE_URL}/records/?skip=1&limit=1", headers=ANALYST_HEADERS)
    check("skip=1 limit=1 returns 1 record", res.status_code, 200)
    assert len(res.json()) == 1
    print("✅ skip=1 limit=1 respected")

    res = requests.get(f"{BASE_URL}/records/?limit=0", headers=ANALYST_HEADERS)
    check("limit=0 returns 400", res.status_code, 400)

    # --- Category filter (case-insensitive) ---
    print("\n[Filtering]")
    res = requests.get(f"{BASE_URL}/records/?category=salary",
        headers=ANALYST_HEADERS)
    check("Lowercase category filter", res.status_code, 200)
    assert len(res.json()) == 1
    print("✅ Case-insensitive category filter works")

    res = requests.get(f"{BASE_URL}/records/?type=income",
        headers=ANALYST_HEADERS)
    check("Type filter income", res.status_code, 200)
    assert len(res.json()) == 2
    print("✅ Type filter returns 2 income records")

    # --- Soft Delete ---
    print("\n[Soft Delete]")
    res = requests.delete(f"{BASE_URL}/records/{record2_id}",
        headers=ADMIN_HEADERS)
    check("Soft delete record", res.status_code, 204)

    res = requests.get(f"{BASE_URL}/records/{record2_id}",
        headers=ANALYST_HEADERS)
    check("Soft deleted record returns 404", res.status_code, 404)

    res = requests.get(f"{BASE_URL}/records/", headers=ANALYST_HEADERS)
    check("Soft deleted record excluded from list", res.status_code, 200)
    ids_in_list = [r["id"] for r in res.json()]
    assert record2_id not in ids_in_list
    print("✅ Soft deleted record not in list")

    # --- Dashboard ---
    print("\n[Dashboard]")
    res = requests.get(f"{BASE_URL}/dashboard/summary",
        headers=VIEWER_HEADERS)
    check("Dashboard summary accessible to viewer", res.status_code, 200)
    data = res.json()
    assert data["total_income"] == 4500.0, \
        f"Expected 4500.0 income, got {data['total_income']}"
    assert data["total_expense"] == 0.0, \
        f"Expected 0.0 expense after soft delete, got {data['total_expense']}"
    assert data["net_balance"] == 4500.0
    print("✅ Dashboard totals correct after soft delete")

    res = requests.get(f"{BASE_URL}/dashboard/categories",
        headers=VIEWER_HEADERS)
    check("Dashboard categories", res.status_code, 200)

    res = requests.get(f"{BASE_URL}/dashboard/trends",
        headers=VIEWER_HEADERS)
    check("Dashboard trends", res.status_code, 200)
    trends = res.json()
    months = [t["month"] for t in trends]
    assert months == sorted(months), "Trends not sorted chronologically"
    print("✅ Monthly trends sorted chronologically")

    res = requests.get(f"{BASE_URL}/dashboard/recent",
        headers=VIEWER_HEADERS)
    check("Dashboard recent", res.status_code, 200)
    assert len(res.json()) <= 5
    print("✅ Recent activity respects limit")

    print("\n" + "=" * 60)
    print("ALL SMOKE TESTS PASSED")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
