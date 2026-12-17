numbers = [1,2,3,2,4,5,1,6,5,6,7]

seen = set()
dup = set()

for i in numbers:
    if i in seen:
        dup.add(i)
    else:
        seen.add(i)

print(seen)
print(dup)