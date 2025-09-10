# def star():
#     n = int(input("Enter number of rows: "));
#     for i in range(0,n):
#         print("*"*(n-i));
#     print("");

# star();

def pattern(n):
    if(n==0):
        return;
    print("*"*n);
    pattern(n-1);

pattern(5);