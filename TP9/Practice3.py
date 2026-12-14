class Student:

    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name


class Teacher:

    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name


class Course:

    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = None
        self.students = []

    def assign_teacher(self, teacher):
        self.teacher = teacher

    def enroll_student(self, student):
        self.students.append(student)

    def show_course_information(self):
        print("\nCourse:", self.course_name)
        print("Course Code:", self.course_code)

        if self.teacher is not None:
            print("Teacher:", self.teacher.name)
        else:
            print("No teacher assigned")

        print("Students:")

        for student in self.students:
            print(student.student_id, student.name)


class University:

    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def show_courses(self):
        print("University:", self.name)

        for course in self.courses:
            course.show_course_information()


# Create students
s1 = Student("S001", "Cheata")
s2 = Student("S002", "Leabhy")
s3 = Student("S003", "Makara")

# Create teacher
t1 = Teacher("T001", "Mr. Vann Visal")

# Create course
c1 = Course("Python OOP", "OOP101")

c1.assign_teacher(t1)

c1.enroll_student(s1)
c1.enroll_student(s2)
c1.enroll_student(s3)

# Create university
university = University("ITC")

university.add_course(c1)
university.show_courses()