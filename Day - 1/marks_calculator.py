tel,hin,eng = map(int,input("Enter marks of Tel,Hindi,Eng:").split())
maths,science = map(int,input("Enter marks of maths,science:").split())
tot=0
if tel<=100 and hin<=100 and eng<=100 and maths<=100 and science<=100:
    tot = tel+hin+eng+maths+science
else:
    print("Incorrect Marks.")
print("Total Marks:",tot)
print("Average :",tot/5)
print("Percentage :",(tot/500)*100)
per = (tot/500)*100
if per>=90 :
    grade = 'A'
elif per>=80 :
    grade = 'B'
elif per>=70 :
    grade = 'C'
elif per>=60 :
    grade = 'D'
else:
    grade = 'E'
print(grade)

if per<0 or per>100:
    print("Invalid Percentage.")
