class Patient:

    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


class Doctor:

    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization


class Appointment:

    def __init__(self, patient, doctor, date, time):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def display(self):
        print("Patient ID:", self.patient.patient_id)
        print("Patient:", self.patient.name)
        print("Doctor ID:", self.doctor.doctor_id)
        print("Specialization:", self.doctor.specialization)
        print("Date:", self.date)
        print("Time:", self.time)


class Hospital:

    def __init__(self, name):
        self.name = name
        self.appointments = []

    def book_appointment(self, patient, doctor, date, time):

        appointment = Appointment(
            patient, doctor, date, time
        )

        self.appointments.append(appointment)

        print("Appointment booked successfully!")

        return appointment

    def cancel_appointment(self, appointment):
        if appointment in self.appointments:
            self.appointments.remove(appointment)
            print("Appointment cancelled!")
        else:
            print("Appointment not found!")

    def show_appointments(self):
        print("\nHospital:", self.name)

        if len(self.appointments) == 0:
            print("No appointments available.")

        for appointment in self.appointments:
            appointment.display()
            print("----------------------")


# Create patients
p1 = Patient("P001", "Nita")
p2 = Patient("P002", "Liza")

# Create doctors
d1 = Doctor("D001", "Cardiology")
d2 = Doctor("D002", "Dentistry")

# Create hospital
hospital = Hospital("Central Hospital")

# Book appointments
a1 = hospital.book_appointment(
    p1, d1, "2026-12-15", "09:00"
)

a2 = hospital.book_appointment(
    p2, d2, "2026-12-15", "10:00"
)

hospital.show_appointments()

# Cancel appointment
hospital.cancel_appointment(a1)

hospital.show_appointments()