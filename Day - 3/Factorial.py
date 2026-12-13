# Factorial Number 
num = int(input("Enter the number:"))
dup = num
fac = 1
while num!=0:
    fac=fac*num
    num=num-1

print(f"Factorial of {dup} is : {fac}")
