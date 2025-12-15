from abc import ABC, abstractmethod
from typing import List, Optional
from .complaint_entity import Complaint
from .auditlog_entity import AuditLog


class ComplaintRepository(ABC):
    """
    Repository interface for Complaint persistence.
    The infrastructure layer will implement this using SQLAlchemy.
    """

    @abstractmethod
    def create_complaint(
        self,
        tenant_id: int,
        user_id: int,
        category: str,
        description: str,
        attachment_url: Optional[str]
    ) -> Complaint:
        pass

    @abstractmethod
    def get_complaints_for_user(
        self,
        tenant_id: int,
        user_id: int
    ) -> List[Complaint]:
        pass

    @abstractmethod
    def update_status(
        self,
        tenant_id: int,
        complaint_id: int,
        new_status: str
    ) -> Complaint:
        pass


class AuditLogRepository(ABC):
    """
    Repository interface for writing audit logs.
    """
    @abstractmethod
    def write_log(
        self,
        tenant_id: int,
        complaint_id: int,
        user_id: int,
        action: str
    ) -> AuditLog:
        pass


class UserRepository(ABC):
    """
    User repository interface (Identity service stub).
    The PoC may use this minimally to simulate role checks.
    """
    @abstractmethod
    def get_user_by_id(self, user_id: int) -> Optional["User"]:
        pass
