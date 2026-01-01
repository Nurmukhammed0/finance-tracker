from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from .. import database, models, schemas, auth

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=schemas.CategoryOut)
def create_category(
    data: schemas.CategoryCreate,
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    category = models.Category(
        name=data.name,
        user_id=current_user.id
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.get("/", response_model=List[schemas.CategoryOut])
def get_categories(
    current_user=Depends(auth.get_current_user),
    db: Session = Depends(database.SessionLocal)
):
    return db.query(models.Category).filter(
        models.Category.user_id == current_user.id
    ).all()
