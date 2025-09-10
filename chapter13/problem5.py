from functools import reduce

l = [111,2,35,5656,33,343,47,66,76,44]

def greater(a,b):
    if(a>b):
        return a 
    return b 

print(reduce(greater,l))