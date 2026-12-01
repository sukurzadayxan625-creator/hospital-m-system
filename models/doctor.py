from models.person import Person


class Doctor(Person):
    def __init__(
        self,
        name,
        surname,
        age,
        phone,
        doctorID=None,
        specialization="",
        experience=0
    ):
        super().__init__(name, surname, age, phone)
        self.doctorID = None if doctorID is None else int(doctorID)
        self.specialization = self.validateText(specialization, "Specialization")

        try:
            self.experience = int(experience)
        except (TypeError, ValueError):
            raise ValueError("Experience must be a whole number.") from None

        if self.experience < 0:
            raise ValueError("Experience cannot be negative.")

    def showInfo(self):
        return (
            f"ID: {self.doctorID} | {self.name} {self.surname} | "
            f"{self.specialization} | {self.experience} years of experience"
        )