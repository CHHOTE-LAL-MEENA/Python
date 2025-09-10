a = int(input("Enter the number whose multiplication table you want to find: "));

# for i in range(1,11):
#     print(i*a);
i = 1;
while(i<11):
    print(f"{a}X{i} = {a * i}");
    i +=1;