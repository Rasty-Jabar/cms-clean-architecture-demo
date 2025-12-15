from datetime import datetime
from cms_poc.app.application.submit_complaint_usecase import SubmitComplaintUseCase
from cms_poc.app.domain.complaint_entity import Complaint
from cms_poc.app.domain.auditlog_entity import AuditLog

# Mock Repositories
class MockComplaintRepo:
    def __init__(self):
        self.saved = None

    def create_complaint(self, tenant_id, user_id, category, description, attachment_url):
        self.saved = Complaint(
            id=1,
            tenant_id=tenant_id,
            user_id=user_id,
            category=category,
            description=description,
            attachment_url=attachment_url,
            status="NEW",
            created_at=datetime.utcnow()
        )
        return self.saved


class MockAuditRepo:
    def __init__(self):
        self.logged = None

    def write_log(self, tenant_id, complaint_id, user_id, action):
        self.logged = AuditLog(
            id=1,
            tenant_id=tenant_id,
            complaint_id=complaint_id,
            user_id=user_id,
            action=action,
            timestamp=datetime.utcnow()
        )
        return self.logged


class MockNotification:
    def __init__(self):
        self.sent = None

    def send_notification(self, user_id, message):
        self.sent = (user_id, message)


def test_submit_complaint_usecase():
    # Setup
    c_repo = MockComplaintRepo()
    a_repo = MockAuditRepo()
    notif = MockNotification()

    usecase = SubmitComplaintUseCase(c_repo, a_repo, notif)

    # Execute
    result = usecase.execute(
        tenant_id=1,
        user_id=10,
        category="Billing",
        description="Test desc",
        attachment_url=None
    )

    # Validate
    assert result.id == 1
    assert c_repo.saved is not None
    assert a_repo.logged is not None
    assert notif.sent[0] == 10
