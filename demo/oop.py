#OOP is object oriented programming (paradim) is a way of  writing computer instructions based on real life objects/things or scenarios.
# The core or Building blocks of oop are classes, objects ,attribes and methods
# An object is an instance of a class. eg uganda is a country, a country is a class and uganda is an object
# A class is the blueprint /original copy of an object.
# an object can have more than one class eg Belinda is a girl , a woman, a person
# To determine which class does an object belong to you use "is a"
# In python if we want to create a class , we use the word class and then followed by the name of a class. 
# syntax of classes
# the name of the class should start with a capital letter.
# class names are always going to be in singular
# A class gives you the properties of an object
class Animal():
    pass# This means to momently ignore something , you will come to it.
class Woman():
    name = "Belinda"
    age = 22
    height = 5.9
    weight = 70
    job = "Developer"
# name , age, height, weight, job : these are attributes/characterics/features/properties
# a partial or fulfillment of attributes create an object eg Belinda,22,5.9,70,developer is an object of a woman
class Lake():
    name = "Victoria"
    location = "Entebbe"
    inhabitants = "Fish"
# paradim is a way of doing things eg how baganda cook food, how indian eat food
Lake.name = "Albert" # the lake is assigned another  object
# we use a dot operator to get the value or property of an object
print(Lake.name)  
print(Lake.location)
# when you create a  function in a class or a function of a class  is called a method
class Car():
    color = "black"
    name = "G-wagon"
    model = "2026"
    # This function talks about how the makes sound
    # This function is now called a method of a car
    def sound():
        return" This car vooms"