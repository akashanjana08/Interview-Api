from fastapi import  APIRouter
from api.v1.routes.interview import router
from api.v1.routes.auth import authrouter


router_api = APIRouter()
router_api.include_router(authrouter, prefix="/auth", tags=["Authentication"])
router_api.include_router(router, prefix="/interview", tags=["Interview"])




