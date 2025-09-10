n = int(input("Enter the number of rows in the Star pattern : "));

# for i in range(1, n+1):
#     print(" "*(n-i), end="");
#     print("*"*(2*i-1), end="");
#     print("");

for i in range(1, n+1):
    for j in range(1, (n+1)-i):
        print(" ",end="");
    for j in range(1, (2*i+1)-1):
        print("*", end="");
    print("");
        