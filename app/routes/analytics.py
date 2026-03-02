from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import SessionLocal
from app.models import Department, User, Expense
router = APIRouter(prefix="/analytics", tags=["Analytics"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

router = APIRouter(prefix="/analytics", tags=["Analytics"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/spend-by-department")
def spend_by_department(db: Session = Depends(get_db)):
    results = (
        db.query(
            Department.name,
            func.sum(Expense.amount).label("total_spend")
        )
        .join(User, User.department_id == Department.id)
        .join(Expense, Expense.user_id == User.id)
        .group_by(Department.name)
        .all()
    )

    return [
        {"department": r[0], "total_spend": float(r[1])}
        for r in results
    ]