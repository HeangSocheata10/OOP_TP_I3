class TheoryCourse:
    def study_theory(self):
        return "Studying Mathematical theory"
class PracticalCourse:
    def do_practice(self):
        return "Performing practical programming"
class DataScienceCourse(TheoryCourse,PracticalCourse):
    def course_info(self):
        return "Course : Data SCcience"
    
course=DataScienceCourse()
print(course.study_theory())
print(course.do_practice())
print(course.course_info())