with open("myfile.txt") as f:
    content = f.read()
    if("python" in content):
        print("Python word is present in this file.")
    else:
        print("Python word is not present in this file.")
