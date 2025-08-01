from app.users.schemas.admin import AdminRead
from app.users.schemas.doctor import DoctorRead
from app.users.schemas.patient import PatientRead
from core.common.constants import RoleEnum

schema_map = {
    RoleEnum.PATIENT: PatientRead,
    RoleEnum.DOCTOR: DoctorRead,
    RoleEnum.ADMIN: AdminRead,
}
