from sqlalchemy.orm import Session
from datetime import datetime
from ..domain.complaint_entity import Complaint
from ..domain.repositories import ComplaintRepository
from .models import ComplaintModel


class ComplaintRepositorySQL(ComplaintRepository):
    """
    SQLAlchemy implementation of ComplaintRepository.
    """

    def __init__(self, db: Session):
        self.db = db

    def create_complaint(self, tenant_id, user_id, category, description, attachment_url):
        model = ComplaintModel(
            tenant_id=tenant_id,
            user_id=user_id,
            category=category,
            description=description,
            attachment_url=attachment_url,
            status="NEW",
            created_at=datetime.utcnow()
        )

        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)

        return Complaint(
            id=model.id,
            tenant_id=model.tenant_id,
            user_id=model.user_id,
            category=model.category,
            description=model.description,
            attachment_url=model.attachment_url,
            status=model.status,
            created_at=model.created_at
        )

    def get_complaints_for_user(self, tenant_id, user_id):
        records = (
            self.db.query(ComplaintModel)
            .filter(
                ComplaintModel.tenant_id == tenant_id,
                ComplaintModel.user_id == user_id
            )
            .all()
        )

        return [
            Complaint(
                id=r.id,
                tenant_id=r.tenant_id,
                user_id=r.user_id,
                category=r.category,
                description=r.description,
                attachment_url=r.attachment_url,
                status=r.status,
                created_at=r.created_at
            )
            for r in records
        ]

    def update_status(self, tenant_id, complaint_id, new_status):
        model = (
            self.db.query(ComplaintModel)
            .filter(
                ComplaintModel.id == complaint_id,
                ComplaintModel.tenant_id == tenant_id
            )
            .first()
        )

        if not model:
            raise ValueError("Complaint not found")

        model.status = new_status
        self.db.commit()
        self.db.refresh(model)

        return Complaint(
            id=model.id,
            tenant_id=model.tenant_id,
            user_id=model.user_id,
            category=model.category,
            description=model.description,
            attachment_url=model.attachment_url,
            status=model.status,
            created_at=model.created_at
        )
