with open("/home/kuro/python/final/a.txt") as f:
    w=f.read().lower()
data=w.split()
freq={}
for x in data:
    if x in freq:
        freq[x]+=1
    else:
        freq[x]=1
for x,y in sorted(freq.items(),key=lambda x:x[1],reverse=True):
    print(x,y)
