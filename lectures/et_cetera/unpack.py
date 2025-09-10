def sum(*nums):
    total = 0
    for i in range(len(nums)):
        total += nums[i]
    return total

def f(*args):
    return type(args)

words = ["y","y","y","y","y","y","y"]

nwords =[word.upper() for word in words]

print(nwords)
