#Another way of creating classes
class Food:
    def __init__(self, fname, fprice, fcalories, fquantity,  ftype):
        self.name = fname # writing this is the same as saying self.name = matooke
        self.price = fprice # fprice is acting as a value to the property price
        self.calories = fcalories
        self.quantity = fquantity
        self.type = ftype
# the first parameter is the brigde btn the properties and parameter we use it to identity the properties of a class
# the first parameter "self" is used to identity the properties of a class.
food1 = Food('matooke', 1000, 500, 10,'starch')
food2 = Food('peas', 500,)

class Animal:
    def __init__(self, name, color, age, owner, breed):
        self.name = name
        self.color = color
        self.age = age
        self.owner = owner
        self.breed = breed
animal1 = Animal('cat','grey',2, 'john', 'persian')
animal2 = Animal('dog','brown',5,'mary','german shepherd')
animal3 = Animal('sheep' , 'white' , 3, 'peter' , 'dorper')
class Dog():
    name = "georgina"
    color = 'black'
    age = '5years'
    owner = 'john'
    breed = 'german shepherd'
# we use objects to access classes
'''
Assignment
using dynamic classes identify atlease 7 classes with altleast 7properties
 and create atlease 4 object for each class.

'''