from typing import Optional
from ..domain.repositories import ComplaintRepository, AuditLogRepository
from ..infrastructure.notification_adapter import NotificationAdapter


class SubmitComplaintUseCase:
    """
    Handles the creation of a new complaint.
    """

    def __init__(
        self,
        complaint_repo: ComplaintRepository,
        audit_repo: AuditLogRepository,
        notification_adapter: NotificationAdapter
    ):
        self.complaint_repo = complaint_repo
        self.audit_repo = audit_repo
        self.notification = notification_adapter

    def execute(
        self,
        tenant_id: int,
        user_id: int,
        category: str,
        description: str,
        attachment_url: Optional[str]
    ):
        # Step 1 — Create complaint
        complaint = self.complaint_repo.create_complaint(
            tenant_id=tenant_id,
            user_id=user_id,
            category=category,
            description=description,
            attachment_url=attachment_url
        )

        # Step 2 — Write audit log
        self.audit_repo.write_log(
            tenant_id=tenant_id,
            complaint_id=complaint.id,
            user_id=user_id,
            action="SUBMIT_COMPLAINT"
        )

        # Step 3 — Trigger notification (mock)
        self.notification.send_notification(
            user_id=user_id,
            message=f"Your complaint #{complaint.id} has been submitted."
        )

        return complaint
