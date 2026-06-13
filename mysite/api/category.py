from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Category
from mysite.database.schema import CategoryOutSchema, CategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix='/category',tags=['Category'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/', response_model=CategoryOutSchema)
async def create_user(user: CategoryInputSchema, db: Session = Depends(get_db)):
    user_db = Category(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@router.get('/', response_model=List[CategoryOutSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(Category).all()

@router.get('/{user_id}', response_model=CategoryOutSchema)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Category).filter(Category.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Category not found",status_code=404)
    return user_db

@router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: CategoryInputSchema, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == user_id).first()
    if not category_db:
        raise HTTPException(detail="Category not found",status_code=404)

    for category_key, category_value in user.dict().items():
        setattr(category_db, category_key, category_value)

    db.commit()
    db.refresh(category_db)
    return {'message': 'Категори был успешно изменен!'}

@router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == user_id).first()
    if not category_db:
        raise HTTPException(detail="Category not found",status_code=404)
    db.delete(category_db)
    db.commit()
    return {'message': 'Категори был успешно удален!'}