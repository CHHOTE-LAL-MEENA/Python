n = int(input("Enter the number of rows : "));

# for i in range(1,n+1):
#     print("*"*i, end="");
#     print(" "*(n-i),end="");
#     print("");

for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end="");
    print("");

# for i in range(1,n+1):
#     print("*"*i, end="");
#     if(i == 2*i):
#       print(" ");
#     print("");
