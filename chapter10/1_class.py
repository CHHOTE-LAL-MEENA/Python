class Employee:
    language = "python" # This is a class attribute.
    salary = 150000

sumit = Employee()
sumit.name = "Sumit" # This is an instance attribute.
print(sumit.name,sumit.language,sumit.salary)

Rahul = Employee()
Rahul.name = "Rahul Saini"
print(Rahul.name,Rahul.language,Rahul.salary)


# Here name is instance attribute and salary and language are class attribut