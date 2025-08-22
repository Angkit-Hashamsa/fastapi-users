from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schema
from ..database import get_db
from ..utils import hash_password,verify_password

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get('/users/{id}', response_model= schema.UsersRes)
def get_user(id:int, db: Session = Depends(get_db)):
    user = db.query(models.Users).filter(models.Users.id == id).first()

    if not user:
        raise  HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"The user with id {id} is not found")

    return user