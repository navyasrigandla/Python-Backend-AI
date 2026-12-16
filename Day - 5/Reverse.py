lt = [1,2,3,4]
i = 0
j = len(lt)-1
while i<j:
    temp=lt[i]
    lt[i]=lt[j]
    lt[j]=temp
    i=i+1
    j=j-1

print(lt)
