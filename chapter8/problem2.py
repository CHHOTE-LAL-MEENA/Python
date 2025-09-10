def convert():
    celsius = int(input("Enter the value of celsius: "));
    Fahrenheit = (celsius*9/5)+32;
    
    return Fahrenheit;

a = convert();
print("The Fahrenheit value is : ",a);