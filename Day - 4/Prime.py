def is_prime(a):
    c=0
    for i in range(1,a+1):
        if a%i==0:
            c+=1

    if c==2:
        return "Prime Number"
    else:
        return "Not a Prime Number"

num = int(input("Enter the number:"))
print(is_prime(num))

