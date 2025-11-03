# security.py
from datetime import datetime, timedelta
from typing import Union, Any
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
import jwt
from jwt import PyJWTError
from sqlalchemy.orm import Session

from app import models
from app.dependencies import get_db

# -----------------------------
# Cấu hình JWT
# -----------------------------
SECRET_KEY = "123456"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15    # access token sống 15 phút
REFRESH_TOKEN_EXPIRE_DAYS = 3       # refresh token sống 3 ngày

# HTTPBearer dùng để đọc header Authorization
reusable_oauth2 = HTTPBearer(scheme_name="Authorization")


# -----------------------------
# Tạo access token
# -----------------------------
def create_access_token(username: Union[str, Any]) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": username, "exp": expire, "type": "access"}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


# -----------------------------
# Tạo refresh token
# -----------------------------
def create_refresh_token(username: Union[str, Any]) -> str:
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {"sub": username, "exp": expire, "type": "refresh"}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


# -----------------------------
# Kiểm tra access token
# -----------------------------
def validate_access_token(
    credentials=Depends(reusable_oauth2)
) -> str:
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != "access":
            raise HTTPException(status_code=401, detail="Invalid token type")
        return payload.get("sub")
    except PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired access token")


# -----------------------------
# Kiểm tra refresh token (nếu muốn validate từ header)
# -----------------------------
def validate_refresh_token(token: str) -> str:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid token type")
        return payload.get("sub")
    except PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")



def admin_required(
    username: str = Depends(validate_access_token),
    db: Session = Depends(get_db)
):
    user = db.query(models.Accounts).filter(models.Accounts.Username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    role = db.query(models.Roles).filter(models.Roles.RoleID == user.RoleID).first()
    if role.RoleName.lower() != "admin":
        raise HTTPException(status_code=403, detail="Only Admin can access this resource")
    return user



def student_required(
    username: str = Depends(validate_access_token),
    db: Session = Depends(get_db)
):
    user = db.query(models.Accounts).filter(models.Accounts.Username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    role = db.query(models.Roles).filter(models.Roles.RoleID == user.RoleID).first()
    if role.RoleName.lower() != "student":
        raise HTTPException(status_code=403, detail="Only Student can access this resource")
    return user