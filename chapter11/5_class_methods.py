class Employee:
    a = 3
    
    @classmethod
    def show(cls):
        print(f"The classs atttribute of a is {cls.a}")

e = Employee()
e.a = 57

e.show()