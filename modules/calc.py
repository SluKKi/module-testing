a = int(input("enter first number: "))
b = int(input("enter second number: "))

def sum(a, b):
    return a + b

def minus(a, b):
    return a - b

def multiple(a, b):
    return a * b

def split(a, b):
    return a / b

ans = int(input("1 - sum, 2 - minus 3 - multiple, 4 - split. Your answer: "))

if ans == 1:
    print(sum(a,b))
elif ans == 2:
    print(minus(a, b))
elif ans == 3:
    print(multiple(a, b))
elif ans == 4:
    print(split(a, b))
