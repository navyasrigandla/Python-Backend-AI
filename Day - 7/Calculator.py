try:
  a,b=map(int,input("Enter 2 numbers:").split())
  op = input("Enter operator:")

  if op=='+':
    res=a+b
  elif op=='-':
    res=a-b
  elif op=='*':
    res=a*b
  elif op=='/':
    res=a/b 
  else:
    res=a%b

  print(res)

except ZeroDivisionError:
   print("Cannot divide by zero")
except ValueError:
   print("Entered wrong input")

finally:
   print("Program Completed")
