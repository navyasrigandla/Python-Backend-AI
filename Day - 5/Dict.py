dict = {
    "Name":"Navya",
    "rollno":"101",
    "Branch":"IT"
}
print(dict)

# Frequency of each character in string

str = input("Enter String:")
dict = {}
for i in str:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1

print(dict)