class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __str__(self):
        return f"Person {self.name} - {self.age}"
obj=Person('Tirth',20)
print(obj)

obj1=None
obj2='TIrth'

print(obj is  obj2)