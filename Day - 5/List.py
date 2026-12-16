marks = [45,65,78,89,74]
tot = 0
for i in range(len(marks)):
    tot += marks[i]

print("Total :",tot)

lar = marks[0]
sm = marks[0]
for i in range(len(marks)):
   if marks[i]>lar:
       lar=marks[i];
   elif marks[i]<sm:
        sm=marks[i]

print(lar)
print(sm)

# Duplicate elements from list
A=[]
B=[]
for i in range(5):
    A.append(int(input(":")))
    B.append(int(input(":")))

print(A," ",B)
C=[]
for i in range(len(A)):
    for j in range(len(B)):
        if A[i]==B[j]:
           C.append(A[i])

print(C)
