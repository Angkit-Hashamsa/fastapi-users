from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import List
from .. import models, schema
from ..database import get_db
from ..utils import hash_password,verify_password
from ..oath import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post('/users',status_code=status.HTTP_201_CREATED, response_model= schema.UserCreatedRes)
def create_user(req: schema.UserCreate, db: Session = Depends(get_db)):

    user = db.query(models.Users).filter(models.Users.email == req.email).first()

    if user:
        raise  HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"email with {req.email} already exists")
    hashed_password = hash_password(req.password)
    req.password = hashed_password
    new_user = models.Users(**req.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/login", response_model= schema.Token)
def login(req: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.email == req.username).first()
    
    if not user or not verify_password(req.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create token
    access_token = create_access_token(
        {"user_id": str(user.id)}
    )
    
    return {"access_token": access_token, "token_type": "bearer"}