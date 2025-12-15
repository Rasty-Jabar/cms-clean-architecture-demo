from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    """
    Simplified domain entity for users.
    Identity service is external, but the complaint service
    still needs minimal knowledge of user_id, tenant_id and role.
    """
    id: int
    tenant_id: int
    role: str     # e.g., "CONSUMER", "STAFF", "MANAGER"
