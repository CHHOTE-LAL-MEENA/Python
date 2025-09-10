def divisible5(n):
    if(n%5==0):
        return True
    return False

a = [1,2,344,5534535,43240,14345,545,8908,9080]

f = list(filter(divisible5,a))
print(f)