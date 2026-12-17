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

marks = {
    "Telugu":85,
    "Hindi":70,
    "English":92,
    "Maths":88,
    "Science":44
}

print(marks.keys()," ",marks.values())
# print items(key,value) marks>80
for sub,mark in marks.items():
    if mark>80:
        print(sub," ",mark)

#total marks
sum=0
for i in marks.values(): 
    sum+=i

print(sum)
