class programmer:
    company = "Microsoft"
    
    def __init__(self, name, salary, pin) :
        self.name = name
        self.salary = salary
        self.pin = pin
    
p = programmer("Sumit Sharma",150000,303301)
print(p.name,p.company,p.salary,p.pin)
c = programmer("Chhotelal Meena",150000,303301)
print(c.name,c.company,c.salary,c.pin)

        