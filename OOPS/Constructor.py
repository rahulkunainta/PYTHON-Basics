class Student:
    Living_in = "Rohru"
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
        #print("Adding new student in Database..")
    def welcome(self):
        print("Welcome Boys")
s1 = Student("Rahul Kunainta", "21", "male")
print(s1.name, s1.age, s1.gender)

s2 = Student("Ishan Kunainta", "16", "male")
print(s2.name, s2.age, s2.gender)

print(Student.Living_in)

s1.welcome()