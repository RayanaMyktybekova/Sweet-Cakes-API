from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import UserProfile
from mysite.database.schema import UserLoginInputSchema, UserProfileOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix='/user', tags=['User'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/', response_model=UserProfileOutSchema)
async def create_user(user: UserLoginInputSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@router.get('/', response_model=List[UserProfileOutSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@router.get('/{user_id}', response_model=UserProfileOutSchema)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="User not found",status_code=404)
    return user_db

@router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: UserLoginInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="User not found",status_code=404)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'User был успешно изменен!'}

@router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="User not found",status_code=404)
    db.delete(user_db)
    db.commit()
    return {'message': 'User был успешно удален!'}

UserLoginInputSchema.model_rebuild()
