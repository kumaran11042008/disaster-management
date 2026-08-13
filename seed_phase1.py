"""
Phase 1 seed script.
Creates one demo account per role so you can log in immediately and
verify authentication end-to-end. Full demo dataset (30 reports, 20
volunteers, etc.) is added in Phase 12.

Run with:
    python seed_phase1.py
"""
from app.database.session import SessionLocal, Base, engine
from app import models  # noqa: F401
from app.models.user import User, UserRole
from app.utils.security import hash_password

Base.metadata.create_all(bind=engine)

DEMO_USERS = [
    {
        "full_name": "Citizen Demo",
        "email": "citizen@demo.com",
        "phone": "9000000001",
        "password": "password123",
        "role": UserRole.CITIZEN,
    },
    {
        "full_name": "Volunteer Demo",
        "email": "volunteer@demo.com",
        "phone": "9000000002",
        "password": "password123",
        "role": UserRole.VOLUNTEER,
    },
    {
        "full_name": "Authority Demo",
        "email": "authority@demo.com",
        "phone": "9000000003",
        "password": "password123",
        "role": UserRole.AUTHORITY,
    },
]


def run():
    db = SessionLocal()
    try:
        for u in DEMO_USERS:
            existing = db.query(User).filter(User.email == u["email"]).first()
            if existing:
                print(f"Skipping (already exists): {u['email']}")
                continue
            user = User(
                full_name=u["full_name"],
                email=u["email"],
                phone=u["phone"],
                hashed_password=hash_password(u["password"]),
                role=u["role"],
            )
            db.add(user)
            print(f"Created: {u['email']} / password123 ({u['role'].value})")
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    run()
    print("\nPhase 1 seed complete.")
