from fastapi import Depends
from sqlalchemy.orm import Session

from ..infrastructure.db import get_db
from ..infrastructure.complaint_repository_sql import ComplaintRepositorySQL
from ..infrastructure.auditlog_repository_sql import AuditLogRepositorySQL
from ..infrastructure.user_repository_sql import UserRepositorySQL
from ..infrastructure.notification_adapter import NotificationAdapter

from ..application.submit_complaint_usecase import SubmitComplaintUseCase
from ..application.list_complaints_usecase import ListMyComplaintsUseCase
from ..application.update_status_usecase import UpdateStatusUseCase

from ..domain.user_entity import User


# ======================
# AUTH STUBS (PoC ONLY)
# ======================

def get_current_consumer():
    """
    Simulates a logged-in consumer user.
    """
    return User(id=1, tenant_id=1, role="CONSUMER")


def get_current_staff():
    """
    Simulates a logged-in staff user.
    """
    return User(id=2, tenant_id=1, role="STAFF")


# ======================
# USE CASE FACTORIES
# ======================

def get_submit_complaint_usecase(db: Session = Depends(get_db)):
    return SubmitComplaintUseCase(
        ComplaintRepositorySQL(db),
        AuditLogRepositorySQL(db),
        NotificationAdapter()
    )


def get_list_complaints_usecase(db: Session = Depends(get_db)):
    return ListMyComplaintsUseCase(
        ComplaintRepositorySQL(db)
    )


def get_update_status_usecase(db: Session = Depends(get_db)):
    return UpdateStatusUseCase(
        ComplaintRepositorySQL(db),
        AuditLogRepositorySQL(db),
        UserRepositorySQL(db)
    )
