# class Animal:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def info(self):
#         print("Animal name",self.name)
#         print("Animal age",self.age)
#
#     def sound(self):
#         print(self.name,"Woof Woof")
#
# class Dog(Animal):
#     def sound(self):
#         print(self.name,"Barks")
#
# class Cat(Animal):
#     def sound(self):
#         print(self.name,"Moew")
#

# class Dog:
#     species = "mammal"
#
#     def __new__(self,name,age):
#         print("__new__ is called")
#         obj = super().__new__(self)
#         return obj
#
#     def __init__(self,name,age):
#         self.species = name
#         self.age = age
#
#     def GetDetail(self):
#         print(self.species,self.age)


# dog = Dog("jackie",22)
# cat = Cat("Pussy",21)
# animal = Animal("Hero",55)
# dog.sound()
# cat.sound()
# animal.sound()


## -- Encapsulation

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = salary
#         self._subSalary = salary * 2
#
#     def GetSalary(self):
#         return self.__salary
#
# class Consultant(Employee):
#     def __init__(self, name, salary):
#         super().__init__(name, salary)
#
#     def GetConsulantSalary(self):
#         return self._subSalary
#
# emp = Employee("Jackie",1000000)
# print(emp.name)
# print(emp.GetSalary())
#
# consultant = Consultant("Jackie", 1000000)
# print(consultant.GetConsulantSalary())


## --Abstraction

from abc import ABC, abstractmethod

class Great(ABC):
    @abstractmethod
    def sayHello(self):
        pass

    @property
    @abstractmethod
    def species(self):
        pass
    def move(self):
        return "Moving 1 place to other"


class English(Great):
    def sayHello(self):
        print("Hello")

    @property
    def species(self):
        return "English"

g = English()
g.sayHello()
print(g.move())
print(g.species)
