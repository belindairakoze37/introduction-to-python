# Principles of OOP are the rules that we adhered to and how we operate
#Abstraction 
# Abstraction is the ability of ignoring details or properties about something (class) and only consider what is important.
class Bank():
    # pass is used to ignore about details of the class
    pass
# inheritance is the ability by a sub-class/ child class/derived class to take on one or more properties and methods of a parent/super class
class Animal():
    name = "cat"
    color = "black"
# we have achieved inheritance by calling the class animal in ()
class Dog(Animal):
    owner = "Belinda"

Dog.name = "Georgina"
Dog.color = "gray"
print(Dog.color)
class Donkey(Dog):
    location = "Masaka"

Donkey.name = "pester" 
Donkey.color = "white"
#any single statement in a method / function in class is called behaviours
#Encapsulation is the ability of things in this world to control access to some information / data.
class Flower():
# this property is public
    name = "rose"
#when you put 2 underscores on the property , you have made that  property protected.
    __color = "red" 
    price = 1000
    origin = "kenya"
# Polymorphism is the ability of an object to take on more than one form or (many forms).eg paranthesis, class
# we use paranthesis for defining a class or function but we can still use them for invoking a function.
# They are the same but perfoming different tasks
# we are concatinating or combining 
print(Flower.name + " is a flower ")
#public is something that can be accessed anywhere by anyone.
#private is when something belongs to something and  can accessed directly by that person only.
# protected  means you can  access something within a class and not outside that class.