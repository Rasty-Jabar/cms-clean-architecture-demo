def test_submit_and_list_complaints(client):
    # Submit
    response = client.post(
        "/tenants/1/complaints/",
        json={
            "category": "Service",
            "description": "Internet slow",
            "attachment_url": None
        }
    )

    assert response.status_code == 200
    complaint_id = response.json()["complaint_id"]

    # List
    list_response = client.get("/tenants/1/complaints/")
    assert list_response.status_code == 200

    data = list_response.json()
    assert len(data) == 1
    assert data[0]["id"] == complaint_id
