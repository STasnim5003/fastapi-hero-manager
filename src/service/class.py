class cat:
    def bark(self):
        print("meow")
cat1=cat()
cat1.bark()

class man:
    def __init__(self, name, age):
      self.name = name
      self.age = age
s1 = man("Toma",35)

print(s1.name)
print(s1.age)

class mybrithday:
    def __init__(self,age):
        self.age = age

    def brithday(self):
        self.age +=1
        print("I am  year old",{self.age})

h1 = mybrithday(7)
h1.brithday()
h1.brithday()

class animal:
    def __init__(self,name):
        self.name=name
    def get__info(self):
        return (f"my name is {self.name}")

c1 = animal("Trisha")
print(c1.get__info())
