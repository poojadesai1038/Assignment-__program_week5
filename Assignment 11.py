class Student:
    college_name = "KHC College"

    def __init__(self, student_name):
        self.student_name = student_name

    def display(self):
        print("Student Name:", self.student_name)
        print("College Name:", self.college_name)
        print()

s1 = Student("Omkar")
s2 = Student("Pooja")
s3 = Student("Rohit")
s4 = Student("Saisha")

s1.display()
s2.display()
s3.display()
s4.display()