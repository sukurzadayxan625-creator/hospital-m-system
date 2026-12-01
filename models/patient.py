from models.person import Person


class Patient(Person):
    bloodGroups = {"A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"}

    def __init__(
        self,
        name,
        surname,
        age,
        phone,
        patientID=None,
        bloodGroup="",
        medicalHistory=""
    ):
        super().__init__(name, surname, age, phone)
        self.patientID = None if patientID is None else int(patientID)
        self._bloodGroup = self.validateText(bloodGroup, "Blood group").upper()

        if self._bloodGroup not in self.bloodGroups:
            raise ValueError(
                "Blood group must be A+, A-, B+, B-, AB+, AB-, O+, or O-."
            )

        self.__medicalHistory = str(medicalHistory).strip()

    @property
    def bloodGroup(self):
        return self._bloodGroup

    def showInfo(self):
        return (
            f"ID: {self.patientID} | {self.name} {self.surname} | "
            f"Age: {self.age} | Blood group: {self.bloodGroup}"
        )

    def getMedicalHistory(self):
        return self.__medicalHistory

    def updateMedicalHistory(self, medicalHistory):
        self.__medicalHistory = str(medicalHistory).strip()
        return self.__medicalHistory