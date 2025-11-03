#userController.py
from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session
from datetime import datetime
from passlib.hash import bcrypt

from app.Security import validate_access_token, admin_required
from schemas.AddNewUserDTO import AddNewUserDTO
from app import models
from app.dependencies import get_db

router = APIRouter(prefix="/users", tags=["users"])


# Dependency kiểm tra admin


# GET tất cả role (chỉ admin)
@router.get("/roles")
def get_roles(admin: models.Accounts = Depends(admin_required), db: Session = Depends(get_db)):
    return db.query(models.Roles).all()


# POST thêm user mới (chỉ admin)
@router.post("/addNewUser")
def add_new_user(user: AddNewUserDTO, admin: models.Accounts = Depends(admin_required), db: Session = Depends(get_db)):
    if db.query(models.Accounts).filter(models.Accounts.Email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    if db.query(models.Accounts).filter(models.Accounts.Username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already registered")

    hashed_password = bcrypt.hash(user.hashed_password[:72])

    new_user = models.Accounts(
        Email=user.email,
        PasswordHash=hashed_password,
        FullName=user.full_name,
        Username=user.username,
        RoleID=user.role_id,
        CreatedAt=user.created_at or datetime.utcnow()
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "Add new user successfully", "user_id": new_user.AccountID}
