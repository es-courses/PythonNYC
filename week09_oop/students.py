
class Student:
    def __init__(self, name):
        self.name = name
        self.email = "N/A"
        self.gpa = None

    def display(self):
        print(f"Student {self.name}, GPA: {self.gpa}")

    def set_email(self, new_email):
        self.email = new_email

    def set_gpa(self, new_gpa):
        try:
            if new_gpa > 0 and new_gpa <= 4.0:
                self.gpa = new_gpa
            else:
                print(f"Invalid gpa {new_gpa}")
        except TypeError:
            print("gpa must be a float")

    def __str__(self):
        return f"Student {self.name}, GPA: {self.gpa}"



s1 = Student("John")
s2 = Student("Mary")

s1.set_gpa(2.9)
s2.set_gpa("abcd")
s2.__birthdate = "abcd"


s1.display()
s2.display()

print(s2.__birthdate)

print(s1)
print(s2)