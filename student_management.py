class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_info(self):
        print(f"name : {self.name}")
        print(f"age : {self.age}")
        print(f"course : {self.course}")


student1 = Student("mehak", 22, "teacher")
student2 = Student("mira", 23, "weber")

student1.display_info()
print()
student2.display_info()
