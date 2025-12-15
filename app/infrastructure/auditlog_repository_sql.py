from sqlalchemy.orm import Session
from datetime import datetime
from ..domain.auditlog_entity import AuditLog
from ..domain.repositories import AuditLogRepository
from .models import AuditLogModel


class AuditLogRepositorySQL(AuditLogRepository):
    """
    SQL implementation of Audit Log repository.
    """

    def __init__(self, db: Session):
        self.db = db

    def write_log(self, tenant_id, complaint_id, user_id, action):
        model = AuditLogModel(
            tenant_id=tenant_id,
            complaint_id=complaint_id,
            user_id=user_id,
            action=action,
            timestamp=datetime.utcnow()
        )

        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)

        return AuditLog(
            id=model.id,
            tenant_id=model.tenant_id,
            complaint_id=model.complaint_id,
            user_id=model.user_id,
            action=model.action,
            timestamp=model.timestamp
        )
