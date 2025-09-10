class Employee:
    language = "python"
    salary = 16000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def greet(self):
        print("Good Morning")

sumit = Employee()
rahul = Employee()
sumit.language = "javaScript" 
sumit.greet()
rahul.getInfo()
sumit.getInfo()
# Employee.getInfo(sumit)