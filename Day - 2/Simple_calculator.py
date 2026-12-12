a,b = map(int,input("Enter 2 numbers:").split())
operator = input("Enter the operator:")
if operator == '+':
    print("Add'n :",a+b)
elif operator == '-':
    print("Sub'n :",a-b)
elif operator == '*':
    print("Mul'n :",a*b)
elif operator == '/':
    if b!=0:
        print("Division :",a/b)
    else:
        print("Undefined")