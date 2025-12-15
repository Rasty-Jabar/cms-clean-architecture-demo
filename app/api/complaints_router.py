from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional, List

from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Form



from ..core.dependencies import (
    get_submit_complaint_usecase,
    get_list_complaints_usecase,
    get_update_status_usecase,
    get_current_consumer,
    get_current_staff
)

from ..application.submit_complaint_usecase import SubmitComplaintUseCase
from ..application.list_complaints_usecase import ListMyComplaintsUseCase
from ..application.update_status_usecase import UpdateStatusUseCase

from ..domain.user_entity import User

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# ============================
# Request Models
# ============================

class SubmitComplaintRequest(BaseModel):
    category: str
    description: str
    attachment_url: Optional[str] = None


class UpdateStatusRequest(BaseModel):
    new_status: str


# ============================
# Endpoints
# ============================

# ---- FR-01: Submit Complaint ----
@router.post("/")
def submit_complaint(
    tenant_id: int,
    data: SubmitComplaintRequest,
    current_user: User = Depends(get_current_consumer),
    usecase: SubmitComplaintUseCase = Depends(get_submit_complaint_usecase)
):
    complaint = usecase.execute(
        tenant_id=tenant_id,
        user_id=current_user.id,
        category=data.category,
        description=data.description,
        attachment_url=data.attachment_url
    )

    return {"message": "Complaint submitted", "complaint_id": complaint.id}


# ---- FR-02: List My Complaints ----
@router.get("/")
def list_my_complaints(
    tenant_id: int,
    current_user: User = Depends(get_current_consumer),
    usecase: ListMyComplaintsUseCase = Depends(get_list_complaints_usecase)
):
    complaints = usecase.execute(tenant_id, current_user.id)
    return complaints

@router.get("/ui-submit-form", response_class=HTMLResponse)
def show_submit_form(request: Request):
    return templates.TemplateResponse("submit_complaint.html", {"request": request})

@router.post("/ui-submit")
@router.post("/ui-submit")
def submit_from_ui(
    tenant_id: int,
    category: str = Form(...),
    description: str = Form(...),
    attachment_url: Optional[str] = Form(None),
    request: Request = None,
    usecase: SubmitComplaintUseCase = Depends(get_submit_complaint_usecase),
    current_user: User = Depends(get_current_consumer),
):

    complaint = usecase.execute(
        tenant_id= tenant_id,
        user_id=current_user.id,
        category=category,
        description=description,
        attachment_url=attachment_url
    )

    return templates.TemplateResponse(
        "submit_complaint.html",
        {"request": request, "message": f"Complaint #{complaint.id} submitted!"}
    )


@router.get("/ui-list", response_class=HTMLResponse)
def list_complaints_ui(
    tenant_id: int,
    request: Request,
    usecase: ListMyComplaintsUseCase = Depends(get_list_complaints_usecase),
    current_user: User = Depends(get_current_consumer)
):

    complaints = usecase.execute(tenant_id, current_user.id)


    return templates.TemplateResponse(
        "list_complaints.html",
        {"request": request, "complaints": complaints}
    )


# ---- FR-11: Update Complaint Status (STAFF ONLY) ----
@router.put("/{complaint_id}/status")
def update_status(
    tenant_id: int,
    complaint_id: int,
    data: UpdateStatusRequest,
    current_user: User = Depends(get_current_staff),
    usecase: UpdateStatusUseCase = Depends(get_update_status_usecase)
):
    updated = usecase.execute(
        tenant_id=tenant_id,
        complaint_id=complaint_id,
        new_status=data.new_status,
        acting_user_id=current_user.id
    )

    return {"message": "Status updated", "complaint_id": updated.id, "new_status": updated.status}
