class li:
    def __init__(self,title):
        self.title=title
    def display(self):
        print(f"title is {self.title}")
class book(li):
    def __init__(self,title,author):
        super().__init__(title)
        self.author=author
    def display(self):
        print(f" boo title is {self.title} and author is {self.author}")
class magzine(li):
    def __init__(self,title,issue):
        super().__init__(title)
        self.issue=issue
    def display(self):
        print(f"magzine name {self.title} and issued on {self.issue}")
class pages:
    def __init__(self,page):
        self.page=page
    def __add__(self,other):
        return self.page + other.page
b=book("power","robert")
m=magzine("poket",1900)
p1=pages(100)
p2=pages(200)
b.display()
m.display()
print(f" total page {p1 +p2}")