class Employee:
    company = "ITC"
    name = "Default name"

    def show(self):
        print(f"The name of the employee is {self.name} and the company is {self.company}")

class coder:
    language = "Python"

    def Language(self):
        print(f"Out of all the languages here is your language: {self.language}")
    
class programmer(Employee,coder):
    company = "ITC Infotech"

    def ShowLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language.")

a = Employee()
b = programmer()

b.show()
b.Language()
b.ShowLanguage()
