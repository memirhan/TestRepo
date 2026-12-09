# examples/security_review_fixture.py

DATABASE_USER = "admin"
DATABASE_PASSWORD = "BugCTI-Demo-Only-2026!"

DATABASE_URL = (
    f"postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}"
    "@db.example.invalid:5432/demo"
)
