from fastapi import APIRouter

from app.api.routes.clients import router as clients_router
from app.api.routes.processes import router as processes_router
from app.api.routes.petitions import router as petitions_router
from app.api.routes.defenses import router as defenses_router

api_router = APIRouter()
api_router.include_router(clients_router)
api_router.include_router(processes_router)
api_router.include_router(petitions_router)
api_router.include_router(defenses_router)