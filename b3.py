class complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def add(self,other):
        real=self.real+other.real
        img=self.img+other.img
        return complex(real,img)
    def display(self):
        print(f"{self.real}+{self.img}i")
n=int(input("enter the no of complex no"))  
cl=[]  
for i in range(n):
    print(f"Enter complex no {i+1}")
    real=int(input("real part"))
    img=int(input("img part"))
    c=complex(real,img)
    cl.append(c)
result=complex(0,0)
for x in cl:
    result=result.add(x)
result.display()