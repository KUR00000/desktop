class person:
    def show(self):
        print("im a person")
class student(person):
    def show1(self):
        print("im student")
s=student()
s.show()
s.show1()