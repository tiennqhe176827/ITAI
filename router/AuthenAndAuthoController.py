#AuthenAndAuthoController.py
from fastapi import APIRouter, HTTPException, Depends

from pydantic import BaseModel
from sqlalchemy.orm import Session
from passlib.hash import bcrypt
from app.Security import create_access_token, create_refresh_token, validate_refresh_token
from app.dependencies import get_db
from app import models
from schemas.LoginRequest import LoginRequest

router = APIRouter(prefix="/auth", tags=["authenAndautho"])


@router.post("/login")
def login(login: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.Accounts).filter(models.Accounts.Username == login.username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not bcrypt.verify(login.password[:72], user.PasswordHash):
        raise HTTPException(status_code=401, detail="Invalid password")

    access_token = create_access_token(user.Username)
    refresh_token = create_refresh_token(user.Username)

    return {
        "username": user.Username,
        "role": user.Roles_.RoleName,
        "userid": user.AccountID,
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }




class RefreshRequest(BaseModel):
    refresh_token: str

@router.post("/refresh")
def refresh_token(data: RefreshRequest):
    try:
        username = validate_refresh_token(data.refresh_token)

        new_access_token = create_access_token(username)

        return {
            "access_token": new_access_token,
            "token_type": "bearer"
        }

    except Exception:
        raise HTTPException(status_code=401, detail="Refresh token invalid or expired")