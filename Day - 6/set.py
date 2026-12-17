A={1,2,3,4,5}
B={4,5,6}
print(A|B)
print(A&B)
print(A-B)
print(A^B)

#remove duplicates from list using set
a = [1,3,4,5,6,7,6,9,3,4]
s = set()
for i in a:
    s.add(i)

print(s)