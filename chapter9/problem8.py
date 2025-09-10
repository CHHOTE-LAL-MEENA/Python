with open("myfile.txt") as f:
    content = f.read()

with open("myfile_copy.txt","w") as f:
    f.write(content)
    