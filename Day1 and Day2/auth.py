from passlib.context import CryptContext
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session  
import database_modals
from database import SessionLocal   
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from jose import JWTError, jwt
from pydantic import BaseModel
from typing import Annotated
from starlette import status

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)
SECRET_KEY="abcdefghijklmnopqrstuvwxyz"
ALGORITHM="HS256"

bycrpt=CryptContext(schemes=['bcrypt'], deprecated='auto' )
oauth_pwd=OAuth2PasswordBearer(tokenUrl='auth/token')

class CreateUserRequest(BaseModel):
    username: str
    password: str
class Token(BaseModel):
    access_token: str
    token_type: str

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency=Annotated[Session, Depends(get_db)]
@router.post('/register', status_code=status.HTTP_201_CREATED)
async def register(user: CreateUserRequest, db: db_dependency):
    hashed_password=bycrpt.hash(user.password)
    db_user=database_modals.User(username=user.username, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"msg":"User created successfully"}

@router.post('/token', response_model=Token)
async def login(form_data: Annotated[OAuth2PasswordRequestForm ,Depends()], db: db_dependency):
    user= authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
              )
    access_token_expires=timedelta(minutes=30)
    token=create_access_token(user.username,user.id,timedelta(minutes=30))

    return {"access_token": token, "token_type": "bearer"}

def authenticate_user(username: str, password: str, db: Session):
    user=db.query(database_modals.User).filter(database_modals.User.username==username).first()
    if not user:
        return False
    if not bycrpt.verify(password, user.password):
        return False
    return user
def create_access_token(username: str, user_id: int, expires_delta: timedelta):
    to_encode={"sub": username, "user_id": user_id}
    expire=datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    encoded_jwt=jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
    


