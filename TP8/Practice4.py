class Student:

    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades

    def average(self):
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Student ID: {self.student_id}\n"
            f"Grades: {self.grades}\n"
            f"Average: {self.average()}"
        )

    def __len__(self):
        return len(self.grades)

    def __repr__(self):
        return (
            f"Student({self.name!r}, "
            f"{self.student_id!r}, {self.grades!r})"
        )


# Create object
s1 = Student("Cheata", "20240400", [96, 99, 95])

print(s1)

print("Number of grades:", len(s1))

print("Representation:", repr(s1))