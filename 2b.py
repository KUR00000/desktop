print("enter your choice")
print("1 insert")
print("2 remove")
print("3 append")
print("4 len")
print("5 pop")
print("6 clear")
print("7 exist")
l=[1,2,3,4]
while True:
    n=int(input("enter your choice"))
    if n==1:
        print("original list",l)
        p=int(input("enter the post"))
        e=int(input("enter the ele "))
        l.insert(p,e)
        print("list after insert",l)
    elif  n==2:
        print("original list",l)
        e=int(input("enter the ele to be removed "))
        l.remove(e)
        print("list after remove",l)
    elif  n==3:
        print("original list",l)
        e=int(input("enter the ele to append "))
        l.append(e)
        print("list after append",l)
    elif  n==4:
        print("list after len",len(l))
    elif  n==5:
        print("original list",l)
        if l:
            l.pop()
        else:
            print("error empty list")
        print("list after pop",l)
    elif  n==6:
        print("original list",l)
        l.clear()
        print("list after clear",l)
    elif  n==7:
        print("original list",l)
        break
    else:
        print("invalid character")