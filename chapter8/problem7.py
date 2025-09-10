def rem(l,word):
    n = [];
    for item in l:
        if not(item == word):
            n.append(item.strip(word));
    return n;

l = ["chhotelal","sumit","Rahul","Rakesh","Shubham"];
print(rem(l,"Shubham"));