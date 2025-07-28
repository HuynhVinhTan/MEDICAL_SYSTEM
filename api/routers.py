from fastapi import APIRouter
# from api.v1.users import router as users_v1


router = APIRouter(redirect_slashes=False)

# router.include_router(users_v1, prefix="/v1", tags=["Users"])
#
#
#
#
# @router.get("/health")
# def health_check():
#     return {"status": "healthy"}



from api.v2.patient import routerPatient
from api.v2.doctor import routerDoctor
from api.v2.admin import routerAdmin

from api.v2.authentication import Login as login_v2
from api.v2.schedule import schedule_router as schedule_v2
from api.v2.certificate import certificate_router as certificate_v2
from api.v2.viewInformation import router_viewInformation as viewInformation_v2

router.include_router(routerAdmin)
router.include_router(routerDoctor)
router.include_router(routerPatient)
router.include_router(login_v2)
router.include_router(schedule_v2)
router.include_router(certificate_v2)
router.include_router(viewInformation_v2)


@router.get("/health")
def health_check():
    return {"status": "healthy"}
