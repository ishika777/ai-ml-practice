# class - blueprint of an object
# object -> instance of class
#
# class doesn't occupy any space in moemory, but object does on its initialization

# class --> properties/attributes + methods/behaviours





# multiple contructors not allowed in python

 


class Student:

    school = "ABC" # class attribute ---> common

    def __init__(self, name):  #constructor
        self.name = name    # instance attribute ---> different for each
        print(f"Hello {self.name}")


st1 = Student("Ishika")

print(Student.school)   # class attribute can be directly called using class name
# print(Student.name)   # this will give error as name is instance attribute

print()

# Instance method
# Ist parameter is self
# can access class as well as instance attributes

# Class method
# qst parameter is cls
# can access class attributes only
# decorator @classmethod is used

# used for general data about class only which is common for all the objects

# Static method
# no compulsory parameter
# CANNOT access class as well as instance attributes
# decorator @staticmethod is used

# used for logic that doesn't used any class attribute for logic building


class Laptop:
    storage_type = "ssd"

    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage

    @classmethod
    def get_storage_type(cls):
        print(f"storage type is {cls.storage_type}")

    def get_info(self):
        print(f"laptop has {self.RAM} RAM & {self.storage} {self.storage_type}")

    @staticmethod
    def calc_discount(price, dis):
        final_price = price - ((dis*price)/100)
        print(f"final price is {final_price}")

l1 = Laptop("16gb", "512gb")

l1.get_info()

Laptop.get_storage_type()
l1.get_storage_type()

l1.calc_discount(30000, 10)


class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        # self.count will create new count vriable as instance variable instead of increasing the coun variable
        Product.count += 1

    @classmethod
    def get_cnt(cls):
        return f"total products created are {cls.count}"


print()
print()

p1 = Product("pen", 10)
p2 = Product("phone", 10_000)
p3 = Product("laptop", 20_000)

print(Product.get_cnt())


# Encapsulation - Wrapping data and func into single unit + data hiding
# Inheritance
# Abstraction - hide the implementation from user
# Polymorphism - use different forms of same method


# protected - inside class + subclass
# private - inside class


# private and protected are ust naming conventions are not really implemented like in jva, c++
# only private is implemented to some extent only


class BankAccount:
    def __init__(self, name, bal, phone):
        self.name = name # public
        self._balance = bal # protected
        self.__phone = phone # private (give error if accesses)


ac1 = BankAccount("ishika", 400, 34234234)

print(ac1.name)
print(ac1._balance)
# print(ac1.__phone)      // error

print(ac1._BankAccount__phone)      # private var can be accessed like this



# parent / base class
class Animal:
    legs = 4
    def __init__(self):
        print("i am animal")


# child / derived class
class Mammal(Animal):
    def __init__(self):
        self.land = True
        print("i am a mammal")


m1 = Mammal()
print(m1.legs, m1.land)

m1.legs = 6
print(m1.legs)


# eg2

class Employee:
    start = "10am"
    end = "6pm"

# single level inheritance
class Admin(Employee):
    def __init__(self, role):
        self.role = role

# multi level inheritance
class Accountant(Admin):
    def __init__(self, salary, role):
        super().__init__(role)
        self.salary = salary


# multiple inheritance
class Staff(Employee, Mammal):
    def __init__(self):
        print("hello")



acnt1 = Accountant(25_000, "CA")

print(acnt1.role, acnt1.salary)





from abc import ABC, abstractmethod   # 👈 missing piece

class Species(ABC):
    @abstractmethod
    def sound(self):
        pass

class Lion(Species):
    def sound(self):
        print("roar")


lion = Lion()
lion.sound()

