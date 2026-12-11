n=int(input("Enter number of products:"))
sum=0
for x in range(n):   
    product=input("Enter product name:")
    price = int(input("Enter price of product:"))
    quantity= int(input("Enter quantity"))
    sum = sum+(price*quantity)

print(sum)
