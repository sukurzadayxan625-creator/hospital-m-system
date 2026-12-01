from datetime import date

from models.doctor import Doctor
from models.hospital import Hospital
from models.patient import Patient


def readRequired(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def readInteger(prompt, minimum):
    while True:
        value = input(prompt).strip()

        try:
            number = int(value)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if number < minimum:
            print(f"Enter a number that is at least {minimum}.")
            continue

        return number


def showMenu():
    print("\n" + "=" * 42)
    print("             HOSPITAL SYSTEM")
    print("=" * 42)
    print("1. Add Doctor")
    print("2. Add Patient")
    print("3. Show All Doctors")
    print("4. Show All Patients")
    print("5. Create Appointment")
    print("6. Show All Appointments")
    print("0. Exit")
    print("=" * 42)


def showDoctors(hospital):
    doctors = hospital.showDoctors()

    if not doctors:
        print("No doctors have been added.")
        return

    for doctor in doctors:
        print(doctor.showInfo())


def showPatients(hospital):
    patients = hospital.showPatients()

    if not patients:
        print("No patients have been added.")
        return

    for patient in patients:
        print(patient.showInfo())


def showAppointments(hospital):
    appointments = hospital.showAppointments()

    if not appointments:
        print("No appointments have been created.")
        return

    for index, appointment in enumerate(appointments, start=1):
        print(f"\nAppointment {index}")
        print(appointment.showInfo())


def addDoctor(hospital):
    name = readRequired("First name: ")
    surname = readRequired("Last name: ")
    age = readInteger("Age: ", 1)
    phone = readRequired("Phone: ")
    specialization = readRequired("Specialization: ")
    experience = readInteger("Years of experience: ", 0)

    doctor = Doctor(
        name,
        surname,
        age,
        phone,
        specialization=specialization,
        experience=experience
    )
    hospital.addDoctor(doctor)

    print("Doctor added successfully.")
    print(doctor.showInfo())


def addPatient(hospital):
    name = readRequired("First name: ")
    surname = readRequired("Last name: ")
    age = readInteger("Age: ", 1)
    phone = readRequired("Phone: ")
    bloodGroup = readRequired(
        "Blood group (A+, A-, B+, B-, AB+, AB-, O+, O-): "
    )
    medicalHistory = input("Medical history (optional): ").strip()

    patient = Patient(
        name,
        surname,
        age,
        phone,
        bloodGroup=bloodGroup,
        medicalHistory=medicalHistory
    )
    hospital.addPatient(patient)

    print("Patient added successfully.")
    print(patient.showInfo())


def createAppointment(hospital):
    doctorID = readInteger("Doctor ID: ", 1)
    patientID = readInteger("Patient ID: ", 1)

    appointmentDate = input(
        f"Date (YYYY-MM-DD, Enter for {date.today().isoformat()}): "
    ).strip()

    if not appointmentDate:
        appointmentDate = date.today().isoformat()

    appointmentTime = input("Time (HH:MM, Enter for 14:30): ").strip() or "14:30"

    appointment = hospital.createAppointment(
        doctorID,
        patientID,
        appointmentDate,
        appointmentTime
    )

    print("Appointment created successfully.")
    print(appointment.showInfo())


def startApp(hospital=None):
    if hospital is None:
        hospital = Hospital("Hospital")

    while True:
        showMenu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            return hospital

        try:
            if choice == "1":
                addDoctor(hospital)
            elif choice == "2":
                addPatient(hospital)
            elif choice == "3":
                showDoctors(hospital)
            elif choice == "4":
                showPatients(hospital)
            elif choice == "5":
                createAppointment(hospital)
            elif choice == "6":
                showAppointments(hospital)
            else:
                print("Invalid option. Choose a number from 0 to 6.")
        except (TypeError, ValueError) as error:
            print(f"Error: {error}")


def main():
    startApp()


if __name__ == "__main__":
    main()