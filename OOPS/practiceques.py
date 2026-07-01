# Create  student class that takes name & marks of 3 subjects are arguments in constructor. Then create a method to print the average.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def get_avg(self):
        sum = 0
        for value in self.marks:
            sum += value
        print("Hi", self.name, "Your avg score is :",sum/3)
s1 = Student("Rahul Kunainta", [98, 93, 77])
s1.get_avg()

