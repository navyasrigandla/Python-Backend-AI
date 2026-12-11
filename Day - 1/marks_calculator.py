tel,hin,eng = map(int,input("Enter marks of Tel,Hindi,Eng:").split())
maths,science = map(int,input("Enter marks of maths,science:").split())
tot = tel+hin+eng+maths+science
print("Total Marks:",tot)
print("Average :",tot/5)
print("Percentage :",(tot/500)*100)
per = (tot/500)*100
if per>90 and per<=100:
    grade = 'A'
elif per>80 and per<=90:
    grade = 'B'
elif per>70 and per<=80:
    grade = 'C'
elif per>60 and per<=70:
    grade = 'D'
else:
    grade = 'E'
print(grade)