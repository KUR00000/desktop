import os
p=os.walk("/home/kuro/python")
for x,y,z in p:
    print("cwd",x)
    for d in y:
        print("folder",d)
    for f in z:
        print("filr",f)