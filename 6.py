import sys
def zd(a,b):
    assert a>0, "a must be greater than 0"
    try:
        c=a/b
    except ZeroDivisionError:
        print("b couldnt be 0")
        sys.exit(0)
    else:
        return c
v1=int(input("enter the no"))
v2=int(input("enter the no"))
v3=zd(v1,v2)
print(v3)