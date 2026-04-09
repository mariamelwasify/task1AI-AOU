class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def can(self, action):
        permissions = {
            "Doctor": ["diagnose", "prescribe", "view"],
            "Nurse": ["update", "view"],
            "Receptionist": ["register", "schedule"],
            "Patient": ["view_own"],
            "Admin": ["all"]
        }

        return action in permissions[self.role] or "all" in permissions[self.role]


class Patient(User):
    def __init__(self, name, problem):
        super().__init__(name, "Patient")
        self.problem = problem

    def view_info(self):
        if self.can("view_own"):
            print(self.name, "problem:", self.problem)
        else:
            print("Access Denied")


class Doctor(User):
    def __init__(self, name):
        super().__init__(name, "Doctor")

    def diagnose(self, patient):
        if self.can("diagnose"):
            print(self.name, "diagnoses", patient.name)
        else:
            print("Access Denied")

    def prescribe(self, patient, medicine):
        if self.can("prescribe"):
            print(self.name, "prescribes", medicine, "to", patient.name)
        else:
            print("Access Denied")


class Nurse(User):
    def __init__(self, name):
        super().__init__(name, "Nurse")

    def update_patient(self, patient):
        if self.can("update"):
            print(self.name, "updates", patient.name)
        else:
            print("Access Denied")


class Receptionist(User):
    def __init__(self, name):
        super().__init__(name, "Receptionist")

    def register(self, patient):
        if self.can("register"):
            print(self.name, "registers", patient.name)
        else:
            print("Access Denied")


class Admin(User):
    def __init__(self, name):
        super().__init__(name, "Admin")

    def manage(self):
        if self.can("all"):
            print(self.name, "manages the system")
        else:
            print("Access Denied")


patient1 = Patient("Mariam", "Headache")
doctor1 = Doctor("Abdallah")
nurse1 = Nurse("Magda")
reception1 = Receptionist("Abdulrahman")
admin1 = Admin("Boss")

patient1.view_info()
reception1.register(patient1)
nurse1.update_patient(patient1)
doctor1.diagnose(patient1)
doctor1.prescribe(patient1, "Paracetamol")
admin1.manage()