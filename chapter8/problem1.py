def greatest():
    a = int(input("Enter number1 :"));
    b = int(input("Enter number2 :"));
    c = int(input("Enter number3 :"));
    return max(a,b,c);

g = greatest();
print("The greatest number is : ",g);

# def greatest(a,b,c):
#     if(a>b and a>c):
#         return a;
#     elif(b>a and b>c):
#         return b;
#     elif(c>a and c>b):
#         return c;
# a=30;
# b=67;
# c=6;

# print(greatest(a,b,c));
