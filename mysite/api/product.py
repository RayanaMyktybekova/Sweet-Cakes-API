from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Product
from mysite.database.schema import ProductInputSchema, ProductOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix='/product', tags=['Product'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/', response_model=ProductOutSchema)
async def create_user(user: ProductInputSchema, db: Session = Depends(get_db)):
    user_db = Product(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@router.get('/', response_model=List[ProductOutSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(Product).all()

@router.get('/{user_id}', response_model=ProductOutSchema)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Product).filter(Product.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Product not found",status_code=404)
    return user_db

@router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: ProductInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(Product).filter(Product.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Product not found",status_code=404)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'Product был успешно изменен!'}

@router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Product).filter(Product.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Product not found",status_code=404)
    db.delete(user_db)
    db.commit()
    return {'message': 'Product был успешно удален!'}