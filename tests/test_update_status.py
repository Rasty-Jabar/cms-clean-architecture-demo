def test_update_status(client, db_session):
    # Setup: Create a STAFF user in the database (required for update_status)
    # The get_current_staff() dependency returns user ID 2, so we need to create that user
    from app.infrastructure.models import UserModel
    
    # Create STAFF user (ID 2) that get_current_staff() expects
    staff_user = UserModel(id=2, tenant_id=1, role="STAFF", email="staff@test.com")
    db_session.add(staff_user)
    db_session.commit()
    
    # First submit a complaint
    response = client.post(
        "/tenants/1/complaints/",
        json={
            "category": "Technical",
            "description": "App crash",
            "attachment_url": None
        }
    )
    complaint_id = response.json()["complaint_id"]

    # Update status
    update_response = client.put(
        f"/tenants/1/complaints/{complaint_id}/status",
        json={"new_status": "IN_PROGRESS"}
    )

    assert update_response.status_code == 200
    assert update_response.json()["new_status"] == "IN_PROGRESS"
