from typing import List, Optional
from fastapi import HTTPException
from app.models.user import User, UserCreate, UserUpdate
from app.data.store import users_db

class UserService:
    @staticmethod
    def get_all() -> List[User]:
        return list(users_db.values())

    @staticmethod
    def get_by_id(user_id: str) -> Optional[User]:
        return users_db.get(user_id)

    @staticmethod
    def create(user_data: UserCreate) -> User:
        # Check for duplicate username
        existing = next(
            (u for u in users_db.values() if u.username == user_data.username),
            None
        )
        if existing:
            raise HTTPException(
                status_code=400,
                detail=f"Username '{user_data.username}' is already taken."
            )
        new_user = User(**user_data.model_dump())
        users_db[new_user.id] = new_user
        return new_user

    @staticmethod
    def update(user_id: str, user_data: UserUpdate) -> Optional[User]:
        user = users_db.get(user_id)
        if not user:
            return None
        update_data = user_data.model_dump(exclude_unset=True)
        updated = user.model_copy(update=update_data)
        users_db[user_id] = updated
        return updated

    @staticmethod
    def delete(user_id: str) -> bool:
        if user_id in users_db:
            del users_db[user_id]
            return True
        return False
