from datetime import datetime

from models.appointment import Appointment
from models.doctor import Doctor
from models.patient import Patient


class Hospital:
    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Hospital name cannot be empty.")

        self.name = name.strip()
        self.doctors = []
        self.patients = []
        self.appointments = []

    def addDoctor(self, doctor):
        if not isinstance(doctor, Doctor):
            raise TypeError("Only Doctor objects can be added as doctors.")

        if doctor.doctorID is None:
            doctor.doctorID = max(
                (item.doctorID for item in self.doctors),
                default=0
            ) + 1

        if any(item.doctorID == doctor.doctorID for item in self.doctors):
            raise ValueError("A doctor with this ID already exists.")

        self.doctors.append(doctor)
        return doctor

    def addPatient(self, patient):
        if not isinstance(patient, Patient):
            raise TypeError("Only Patient objects can be added as patients.")

        if patient.patientID is None:
            patient.patientID = max(
                (item.patientID for item in self.patients),
                default=100
            ) + 1

        if any(item.patientID == patient.patientID for item in self.patients):
            raise ValueError("A patient with this ID already exists.")

        self.patients.append(patient)
        return patient

    def showDoctors(self):
        return list(self.doctors)

    def showPatients(self):
        return list(self.patients)

    def createAppointment(self, doctorID, patientID, date, time="09:00"):
        try:
            doctorID = int(doctorID)
            patientID = int(patientID)
        except (TypeError, ValueError):
            raise ValueError(
                "Doctor and patient IDs must be whole numbers."
            ) from None

        doctor = next(
            (item for item in self.doctors if item.doctorID == doctorID),
            None
        )
        patient = next(
            (item for item in self.patients if item.patientID == patientID),
            None
        )

        if doctor is None:
            raise ValueError("Doctor ID was not found.")

        if patient is None:
            raise ValueError("Patient ID was not found.")

        try:
            appointmentDate = datetime.strptime(
                date, "%Y-%m-%d"
            ).date().isoformat()
        except (TypeError, ValueError):
            raise ValueError("Date must use YYYY-MM-DD format.") from None

        try:
            appointmentTime = datetime.strptime(
                time, "%H:%M"
            ).strftime("%H:%M")
        except (TypeError, ValueError):
            raise ValueError("Time must use 24-hour HH:MM format.") from None

        for appointment in self.appointments:
            sameSlot = (
                appointment.date == appointmentDate
                and appointment.time == appointmentTime
            )
            doctorBusy = appointment.doctor.doctorID == doctor.doctorID
            patientBusy = appointment.patient.patientID == patient.patientID

            if sameSlot and (doctorBusy or patientBusy):
                raise ValueError(
                    "The doctor or patient already has an appointment at that time."
                )

        appointmentID = max(
            (item.appointmentID for item in self.appointments),
            default=0
        ) + 1

        appointment = Appointment(
            appointmentID,
            doctor,
            patient,
            appointmentDate,
            appointmentTime
        )
        self.appointments.append(appointment)
        return appointment

    def showAppointments(self):
        return list(self.appointments)