def add(a,b):
    return a+b

def square(num):
    return num*num

def EvenOdd(a):
    if a%2==0:
         return "Even Number"
    else:
        return "Odd Number"
    
a,b=map(int,input("Enter two numbers:").split())
print(f"Addition of {a},{b} is {add(a,b)}")
print(f"Square of a number is: {square(5)}")

res = EvenOdd(int(input("Enter number:")))
print(res)

