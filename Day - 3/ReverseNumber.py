num = int(input("Enter the number:"))
num1 = num
rev=0
while num!=0:
    rev=rev*10+(num%10)
    num=num//10

print(f"Reverse Number of {num1} is {rev}")