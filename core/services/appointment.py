from app.users.schemas.appointment import CreateAppointment

from core.models import Appointment
from core.services.query import verifier
from core.common.Base import BaseService
from app.users.schemas.schedule import ScheduleGeneral
from sqlalchemy import select

class Appointments(BaseService):
            async def check_schedule_conflict(self, requires: ScheduleGeneral):
                select()

            async def get_available_schedule_by_doctor(self, appointment: CreateAppointment):
                verifier.validTimeFuture(appointment.appointment_at)
                new_appointment = Appointment(
                    patient_id=appointment.patient_id,
                    doctor_id=appointment.doctor_id,
                    status=appointment.status,
                    appointment_at=appointment.appointment_at
                )
                await self._save(new_appointment)
                return new_appointment
