from ..domain.repositories import ComplaintRepository


class ListMyComplaintsUseCase:
    """
    Retrieves all complaints for a specific user within a tenant.
    """

    def __init__(self, complaint_repo: ComplaintRepository):
        self.complaint_repo = complaint_repo

    def execute(self, tenant_id: int, user_id: int):
        return self.complaint_repo.get_complaints_for_user(
            tenant_id=tenant_id,
            user_id=user_id
        )
