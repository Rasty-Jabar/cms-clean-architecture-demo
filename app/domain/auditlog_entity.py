from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class AuditLog:
    """
    Domain entity for audit logging of complaint actions.
    """
    id: Optional[int]
    tenant_id: int
    complaint_id: int
    user_id: int
    action: str
    timestamp: datetime
