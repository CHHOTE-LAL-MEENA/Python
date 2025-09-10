class Employee:

    def __init__(self):
        print("Constructor of Employee.")
    a = 1

class programmer(Employee):

    def __init__(self):
        super().__init__()
        print("Constructor of Programmer.")
    b = 4

class manager(programmer):

    def __init__(self):
        super().__init__()
        print("Constructor of Manager.")
    c = 8

# O = Employee()
# print(O.a)  # prints the a attribute.
# print(O.b) # shows an error as there is no b attribute in Employee class.

# O = programmer()
# print(O.a, O.b)

O = manager()
print(O.a, O.b, O.c)
