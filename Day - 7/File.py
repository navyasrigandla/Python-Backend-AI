with open("Notes.txt","w") as file:
    file.write("Today I learned exception handling.")

with open("Notes.txt","r") as file:
    print(file.read())

# a -  adds a new sentence from the last line of file.
next = input("Enter anything you like:")
print("\n")
with open("Notes.txt","a") as file:
    file.write(f"\n{next}")


# Reading File line by line
with open("Notes.txt","r") as file:
    lines=file.readlines()

for number,line in enumerate(lines,start=1):
    print(number,line.strip()) 