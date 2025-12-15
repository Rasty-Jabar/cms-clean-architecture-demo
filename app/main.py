from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .infrastructure.db import Base, engine
from .api.complaints_router import router as complaints_router
from fastapi.templating import Jinja2Templates
from fastapi import Request

# Create DB tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CMS PoC - Complaint Service")

templates = Jinja2Templates(directory="templates")


# Allow Swagger, browsers, etc.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(complaints_router, prefix="/tenants/{tenant_id}/complaints")


@app.get("/")
def root():
    return {"message": "CMS PoC is running"}
