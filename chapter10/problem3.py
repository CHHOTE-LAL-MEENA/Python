class Demo:
    a = 4

O = Demo()
print(O.a)  # print the class attribute becuase instance attribute is not present.
O.a = 0  # Instance attribute is set
print(O.a)  # prints the instance attribute because instance attribute is present.
print(Demo.a)  # prints the class attribute.