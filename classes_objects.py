# classes_objects.py

class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("Student Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)

# Creating objects
student1 = Student("Riya", 24, "Python")
student2 = Student("Rahul", 21, "Data Science")

student1.display_details()
print()
student2.display_details()
