from ..domain.repositories import ComplaintRepository, AuditLogRepository, UserRepository


class UpdateStatusUseCase:
    """
    Allows staff to update the complaint status (FR-11).
    """

    def __init__(
        self,
        complaint_repo: ComplaintRepository,
        audit_repo: AuditLogRepository,
        user_repo: UserRepository
    ):
        self.complaint_repo = complaint_repo
        self.audit_repo = audit_repo
        self.user_repo = user_repo

    def execute(
        self,
        tenant_id: int,
        complaint_id: int,
        new_status: str,
        acting_user_id: int
    ):
        # Step 1 — check user role
        user = self.user_repo.get_user_by_id(acting_user_id)
        if not user:
            raise ValueError("User not found")

        if user.role != "STAFF":
            raise PermissionError("Only staff can update complaint status")

        # Step 2 — update complaint
        updated = self.complaint_repo.update_status(
            tenant_id=tenant_id,
            complaint_id=complaint_id,
            new_status=new_status
        )

        # Step 3 — write audit log
        self.audit_repo.write_log(
            tenant_id=tenant_id,
            complaint_id=complaint_id,
            user_id=acting_user_id,
            action=f"UPDATE_STATUS_TO_{new_status}"
        )

        return updated
