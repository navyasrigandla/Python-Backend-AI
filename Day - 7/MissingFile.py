try:
    with open("Notes2.txt","w") as file:
        file.write("Hello all.")

except FileNotFoundError:
    print("Notes2.txt was not found.")

with open("Notes2.txt","r") as file:
    print(file.read())
