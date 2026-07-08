student={}
n=int(input("enter the no of student"))
for i in range(n):
    name=input("enter the name")
    mark=int(input("enter the marks"))
    student[name]=mark
for x,y in student.items():
    print(f"{x} obtained {y}")
avg=sum(student.values())/n
topper=max(student,key=student.get)
print("summary report\n")
print("avg",avg)
print("topper",topper)
print("max mark",student[topper])
print("min marks",min(student.values()))