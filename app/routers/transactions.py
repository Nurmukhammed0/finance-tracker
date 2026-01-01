from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import schemas, models, database, auth

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/", response_model=schemas.TransactionOut)
def create_transaction(
    tx: schemas.TransactionCreate,
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    # 🔒 Валидация типа транзакции
    if tx.type not in ["income", "expense"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid transaction type"
        )

    transaction = models.Transaction(
        amount=tx.amount,
        category=tx.category,
        type=tx.type,
        user_id=current_user.id
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


@router.get("/", response_model=List[schemas.TransactionOut])
def get_transactions(
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    return db.query(models.Transaction).filter(
        models.Transaction.user_id == current_user.id
    ).all()
