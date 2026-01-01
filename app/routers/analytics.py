from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date

from .. import schemas,database, models, auth

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.post("/", response_model=schemas.TransactionOut)
def get_transactions(
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    return db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()

def create_transaction(
    tx: schemas.TransactionCreate,
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    category = db.query(models.Category).filter(
        models.Category.id == tx.category_id,
        models.Category.user_id == current_user.id
    ).first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    transaction = models.Transaction(
        amount=tx.amount,
        type=tx.type,
        category_id=tx.category_id,
        user_id=current_user.id
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

@router.get("/balance")
def get_balance(
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    income = db.query(func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == current_user.id,
        models.Transaction.type == "income"
    ).scalar() or 0

    expense = db.query(func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == current_user.id,
        models.Transaction.type == "expense"
    ).scalar() or 0

    return {
        "income": income,
        "expense": expense,
        "balance": income - expense
    }

@router.get("/period")
def analytics_by_period(
    start: date,
    end: date,
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    data = db.query(
        models.Transaction.type,
        func.sum(models.Transaction.amount)
    ).filter(
        models.Transaction.user_id == current_user.id,
        models.Transaction.created_at.between(start, end)
    ).group_by(models.Transaction.type).all()

    result = {t[0]: t[1] for t in data}
    return {
        "income": result.get("income", 0),
        "expense": result.get("expense", 0),
        "balance": result.get("income", 0) - result.get("expense", 0)
    }
