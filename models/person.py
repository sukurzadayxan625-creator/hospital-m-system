class Person:
    def __init__(self, name, surname, age, phone):
        self.name = self.validateText(name, "Name")
        self.surname = self.validateText(surname, "Surname")

        try:
            self.age = int(age)
        except (TypeError, ValueError):
            raise ValueError("Age must be a whole number.") from None

        if self.age <= 0:
            raise ValueError("Age must be greater than zero.")

        self.phone = self.validateText(phone, "Phone")

    @staticmethod
    def validateText(value, fieldName):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{fieldName} cannot be empty.")
        return value.strip()

    def showInfo(self):
        return f"{self.name} {self.surname}, age {self.age}"