from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Complaint:
    """
    Pure domain entity for representing a Complaint.
    Framework-agnostic and contains no SQL/HTTP logic.
    """
    id: Optional[int]
    tenant_id: int
    user_id: int
    category: str
    description: str
    attachment_url: Optional[str]
    status: str
    created_at: datetime
