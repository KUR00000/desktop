with open("/home/kuro/python/final/5.txt") as f:
    l=f.readlines()
data=[x.strip() for x in l]
data.sort()
with open("ou2.txt","w") as of:
    for x in data:
        of.write(x+"\n")