with open("myfile.txt") as f:
    data = f.read()
    Newdata = data.replace("Sumit","####")

with open("myfile.txt","w") as f:
    f.write(Newdata);
    