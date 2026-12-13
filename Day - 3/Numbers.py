# Numbers 1-100
for i in range(1,101):
    print(i)

#Even Numbers 1 - 50
for i in range(1,50):
    if i%2==0 :
        print(i)

# Multiplication Table of a number
number = int(input("Enter the number:"))
for i in range(1,11):
    print(f"{number} * {i} = {number * i} ")

#sum of N natural numbers
n = int(input("Enter the number:"))
sum = 0 
for i in range(1,n+1):
    sum+=i 

print(f"Sum of {n} Natural Numbers is {sum}. ")