# f = open("myfile.txt");
# data = f.read();
# if("Sumit" in data):
#     print("Sumit is present in the content.");
# else:
#     print("Sumit is not present in the content.");

# f.close();

with open("myfile.txt") as f:
    data = f.read();
    if("Sumit" in data):
        print("Sumit is present in the content.");
    else:
        print("Sumit is not present in the content.");
