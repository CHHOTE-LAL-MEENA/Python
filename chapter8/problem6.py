def conversion():
    Inches= int(input("Enter the value of Inches: "));
    Centimeters = Inches*2.54;
    
    return Centimeters;

a = conversion();
print("The value in Centimeters is : ",a);