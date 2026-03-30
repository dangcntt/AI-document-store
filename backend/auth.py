from datetime import datetime, timedelta
from jose import JWTError, jwt
import bcrypt
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from database import users_collection
import os

SECRET_KEY = os.getenv("JWT_SECRET", "super-secret-key-ai-doc-store-2026")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7 # 7 days hạn

# Mong đợi Token nằm ở header Authorization: Bearer ...
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

router = APIRouter()

class UserCreate(BaseModel):
    username: str
    password: str

class APIKeysUpdate(BaseModel):
    gemini_key: str | None = None
    openai_key: str | None = None

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Không thể xác thực thông tin (Token không hợp lệ)",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
        
    user = await users_collection.find_one({"username": username})
    if user is None:
        raise credentials_exception
    return user

@router.post("/register")
async def register(user: UserCreate):
    existing_user = await users_collection.find_one({"username": user.username})
    if existing_user:
        raise HTTPException(status_code=400, detail="Tài khoản đã tồn tại")
        
    hashed_password = get_password_hash(user.password)
    new_user = {"username": user.username, "hashed_password": hashed_password}
    result = await users_collection.insert_one(new_user)
    
    return {"message": "Đăng ký thành công", "user_id": str(result.inserted_id)}

@router.get("/keys")
async def get_keys(current_user: dict = Depends(get_current_user)):
    return {
        "has_gemini": bool(current_user.get("gemini_api_key")),
        "has_openai": bool(current_user.get("openai_api_key"))
    }

@router.post("/keys")
async def update_keys(keys: APIKeysUpdate, current_user: dict = Depends(get_current_user)):
    update_data = {}
    if keys.gemini_key is not None:
        update_data["gemini_api_key"] = keys.gemini_key.strip()
    if keys.openai_key is not None:
        update_data["openai_api_key"] = keys.openai_key.strip()
        
    if update_data:
        from database import users_collection
        await users_collection.update_one({"username": current_user["username"]}, {"$set": update_data})
        
    return {"message": "Cập nhật API Key thành công"}

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    db_user = await users_collection.find_one({"username": form_data.username})
    if not db_user or not verify_password(form_data.password, db_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Sai username hoặc password")
        
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": form_data.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer", "username": form_data.username}
