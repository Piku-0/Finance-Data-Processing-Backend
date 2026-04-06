from fastapi import Header, HTTPException, Depends
from typing import Optional, List
from app.models.common import Role, UserStatus
from app.models.user import User
from app.data.store import users_db

async def get_current_user(
    x_user_id: Optional[str] = Header(None, alias="X-User-Id"),
    x_role: Optional[Role] = Header(None, alias="X-Role")
) -> User:
    """Resolve user from headers and enforce active status and role consistency."""
    if not x_user_id or not x_role:
        raise HTTPException(status_code=403, detail="Missing X-User-Id or X-Role header")
    
    user = users_db.get(x_user_id)
    if not user:
        raise HTTPException(status_code=403, detail="User not found")
        
    if user.status != UserStatus.ACTIVE:
        raise HTTPException(status_code=403, detail="User is inactive")
        
    if user.role != x_role:
        raise HTTPException(status_code=403, detail="Role mismatch")
        
    return user

class RoleGuard:
    """Dependency injecting class for RBAC checks."""
    def __init__(self, allowed_roles: List[Role]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: User = Depends(get_current_user)) -> User:
        if user.role not in self.allowed_roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return user

# Pre-configured role guards to be injected via FastAPI Depends(...)
admin_guard = RoleGuard([Role.ADMIN])
analyst_guard = RoleGuard([Role.ADMIN, Role.ANALYST])
viewer_guard = RoleGuard([Role.ADMIN, Role.ANALYST, Role.VIEWER])
