"""function insideclass is called method and class is a blueprint of object"""
"self  is a reference to the current instance of the class and is used to access variables that belong to the class"
"self.name is attribute of the class and it is same as variable of the class"
"def __init__ is a constructor and it is used to initialize the object of the class"
class Student:
    def __init__(self, name, age, city, marks):  # constructor: runs when an object is created
        self.name = name
        self.age = age
        self.city = city
        self.marks = marks

    def display(self):  # same indentation as __init__, so it's a method
        return (f"Name: {self.name}\n"
                f"Age: {self.age}\n"
                f"City: {self.city}\n"
                f"Marks: {self.marks}\n")


s1 = Student("ram", 20, "delhi", 90)
s2 = Student("hari", 12, "mumbai", 89)

print(s1.display())
print(s2.display())