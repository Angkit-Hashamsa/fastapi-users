from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from .schema import TokeData
from fastapi import Depends, status, HTTPException
from . import database,models
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

outh2_scheme = OAuth2PasswordBearer(tokenUrl='auth/login')

# Secret key (keep this safe, don’t hardcode in prod, use env vars)
SECRET_KEY = "eaf8b96d78068c9cf46c89a5a89494c6f607227d2cae7649f2d597ce6d283539"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def create_access_token(data: dict):
    """Generate a JWT token with expiration"""
    to_encode = data.copy()
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        claims=to_encode,
        key=SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


def verify_access_token(token:str, credential_exceptions):

    try:
        payload = jwt.decode(token=token, key=SECRET_KEY, algorithms=[ALGORITHM])
        id:str = payload.get("user_id")

        if not id:
            raise  credential_exceptions
        
        token_data = TokeData(id = id)
        
    except JWTError:
        raise credential_exceptions
    
    return token_data



def get_current_user(token: str = Depends(outh2_scheme), db: Session = Depends(database.get_db)):
    credential_exceptions = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = verify_access_token(token, credential_exceptions)
    
    curr_user = db.query(models.Users).filter(models.Users.id == token.id).first()
    return curr_user