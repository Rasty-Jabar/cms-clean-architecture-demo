class NotificationAdapter:
    """
    Mock adapter for Notification Service.
    In the real system, this would call email/SMS providers.
    """

    def send_notification(self, user_id: int, message: str):
        print(f"[Notification] To user {user_id}: {message}")
