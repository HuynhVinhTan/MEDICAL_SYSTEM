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


from api.v1.register import register as register_v1

from api.v1.authentication import Login as login_v1
from api.v1.schedule import schedule_router as schedule_v1
from api.v1.certificate import certificate_router as certificate_v1
from api.v1.viewInformation import router_viewInformation as viewInformation_v1

router.include_router(register_v1)
router.include_router(login_v1)
router.include_router(schedule_v1)
router.include_router(certificate_v1)
router.include_router(viewInformation_v1)


@router.get("/health")
def health_check():
    return {"status": "healthy"}
