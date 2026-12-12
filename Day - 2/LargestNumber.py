num1,num2,num3 = map(int,input("Enter 3 numbers:").split())
if num1>=num2 and num1>=num3:
    print("Largest Number:",num1)
elif num2>=num1 and num2>=num3:
    print("Largest Number:",num2)
else:
    print("Largest Number:",num3)