class Employee:
    language = "python"
    salary = 18000

    def __init__(self, name, salary, language): #It is self called.
        self.name = name
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def greet():
        print("Good Morning.")

sumit = Employee("chhotelal",130000,"JavaScript")
sumit.getInfo()
print(sumit.name,sumit.salary,sumit.language)

# rohan = Employee()
        