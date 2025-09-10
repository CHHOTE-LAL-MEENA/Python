with open("myfile.txt") as f:
    content1 = f.read()

with open("myfile_copy.txt") as f:
    content2 = f.read()

if(content1==content2):
    print("Yes These files are Identical.")
else:
    print("No These files are not Identical.")
