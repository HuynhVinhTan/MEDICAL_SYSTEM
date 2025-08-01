from core.common.Base import BaseModel, BaseTimeToDetermine
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship


class ScheduleDoctor(BaseModel, BaseTimeToDetermine):
    __tablename__ = 'schedule_doctor'
    # Forkey
    doctor_id = Column(Integer, ForeignKey('doctor.id'))


    note = Column(String)
    #relationship
    doctor = relationship("Doctor", back_populates="schedules")
    schedule_appointments = relationship("ScheduleAppointmentDetail", back_populates="schedule_doctors")

class ScheduleAppointmentDetail(BaseModel, BaseTimeToDetermine):
    __tablename__ = 'schedule_appointment_detail'
    # Forkey
    scheduleDoctor_id = Column(Integer, ForeignKey('schedule_doctor.id'))
    appointment_id = Column(Integer, ForeignKey('appointment.id'), unique=True)
    schedule_doctors = relationship("ScheduleDoctor", back_populates="schedule_appointments")
    appointment = relationship("Appointment", back_populates="schedule_appointments", uselist=False)