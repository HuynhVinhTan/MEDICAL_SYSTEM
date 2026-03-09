from fastapi import APIRouter


router = APIRouter(redirect_slashes=False)




from api.v1.users import router as users_v1
from api.v1.authentication import Login as Login_v1
from api.v1.schedule import schedule_router as schedule_router_v1
router.include_router(users_v1)
router.include_router(Login_v1)
router.include_router(schedule_router_v1)




@router.get("/health")
def health_check():
    return {"status": "healthy"}
