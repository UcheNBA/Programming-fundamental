class Person:
    def __init__(self,name):
        self.name = name


class student(Person):
    def study(self):
        return f"{self.name} is studing."


class Teacher(Person):
    def teach(self):
        return f"{self.name} is teaching."                                               


s = student("Uche")
t = Teacher("john")

print(s.study())
print(t.teach())
