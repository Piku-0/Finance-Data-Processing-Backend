from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.models.user import User, UserCreate, UserUpdate
from app.services.user_service import UserService
from app.middleware.auth import admin_guard

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=List[User], dependencies=[Depends(admin_guard)])
def list_users():
    return UserService.get_all()

@router.get("/{user_id}", response_model=User, dependencies=[Depends(admin_guard)])
def get_user(user_id: str):
    user = UserService.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED, dependencies=[Depends(admin_guard)])
def create_user(user_data: UserCreate):
    return UserService.create(user_data)

@router.patch("/{user_id}", response_model=User, dependencies=[Depends(admin_guard)])
def update_user(user_id: str, user_data: UserUpdate):
    user = UserService.update(user_id, user_data)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(admin_guard)])
def delete_user(user_id: str):
    success = UserService.delete(user_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return None
