from typing import Dict
from app.models.common import Role, UserStatus
from app.models.user import User
from app.models.record import FinancialRecord

# In-memory dictionaries acting as our datastore
users_db: Dict[str, User] = {}
records_db: Dict[str, FinancialRecord] = {}

def init_seed_data():
    """Seed exactly one active User instance per role at startup."""
    # Hardcoded valid UUID4s to make manual testing predictable
    admin_id = "f47ac10b-58cc-4372-a567-0e02b2c3d479"
    analyst_id = "3d8182cb-2309-4089-a292-1fb8de595b16"
    viewer_id = "26dbccfd-12b2-4d08-a53c-1b7774bed7ff"

    users_db[admin_id] = User(
        id=admin_id,
        username="admin_user",
        role=Role.ADMIN,
        status=UserStatus.ACTIVE
    )
    
    users_db[analyst_id] = User(
        id=analyst_id,
        username="analyst_user",
        role=Role.ANALYST,
        status=UserStatus.ACTIVE
    )
    
    users_db[viewer_id] = User(
        id=viewer_id,
        username="viewer_user",
        role=Role.VIEWER,
        status=UserStatus.ACTIVE
    )

# Run seed instantiation upon importing this module
init_seed_data()
