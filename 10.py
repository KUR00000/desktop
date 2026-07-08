import csv
with open("/home/kuro/python/final/data.csv") as f:
    data=list(csv.DictReader(f))
print("cloumn",data[0].keys())
c=input("enter the column")
n=[]
for x in data:
    try:
        n.append(float(x[c]))
    except:
        pass
op=input("enter min/max/avg")
if op=="min":
    print(min(n))
elif op=="avg":
    print(sum(n)/len(n))