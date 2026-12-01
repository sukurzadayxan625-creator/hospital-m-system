class Appointment:
    def __init__(
        self,
        appointmentID,
        doctor,
        patient,
        date,
        time="09:00",
        status="Scheduled"
    ):
        self.appointmentID = appointmentID
        self.doctor = doctor
        self.patient = patient
        self.date = date
        self.time = time
        self.status = status

    def showInfo(self):
        return (
            f"Appointment ID: {self.appointmentID}\n"
            f"Doctor: {self.doctor.name} {self.doctor.surname}\n"
            f"Patient: {self.patient.name} {self.patient.surname}\n"
            f"Date: {self.date}\n"
            f"Time: {self.time}\n"
            f"Status: {self.status}"
        )