import math
l=[]
n=int(input("enter the no ele"))
for i in range(n):
    v=int(input(f"enter the {i+1} ele"))
    l.append(v)
mean=sum(l)/n
var=sum((x-mean)**2 for x in l)/n
sd=math.sqrt(var)
print(mean)
print(var)
print(sd)

