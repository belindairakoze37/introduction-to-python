# data types are categories of values that we store in the memory eg 
# 1 numeric eg int,float,complex
# 2 string
# 3 sequence eg list , tuple and range
# 4 mapping eg dictionary
# 5 boolean
# 6 set
# integers(int) are whole numbers from zero to any number without a decimal or fraction
my_num = 200
print(type(my_num))
# a float is any number with a decimal point eg 0.0
my_num = 200.0
print(type(my_num))
# let my_num = 200; var my_num = 200; if it's for c language you would say int my_num = 200;
# complex number is a number with two parts i.e a real part and an imaginary part.
num1 = 2+3j
# string is a collection of characters(alphabetical characters) eg our name and any value in quotes is called a string. we identify them with quotes
my_name = "Belinda"
my_num = "200"
# the process of creating a variable is  called declaring
# the process of giving a value to a variable is called initializing or assigning 
# in python we declare and initialize at the same time or once
# sequences:type of data in programming that stores multiple values of any kind in an ordered way (one after another).
#lists: are variables that can store more than one value of any kind at time. lists are identified by square brackets
numbers = []
numbers2 = [5,10,15]
print(my_name)
print(type(numbers2))
print(numbers2)
print(numbers2[0])
print(numbers2[2])
print(numbers2[-2])
print(numbers2[1] + numbers2[-1])
print(numbers2[2] - numbers2[-3])
myStuff = ["ozzy",10,20,[40,60]]
# replace a value in a list; variable name [index /position of the values you want to replace] = value you want to replace it.
myStuff[2] = 50 # for replacing a value in a list
print(myStuff)
print(myStuff[3][0])
print(myStuff[-1][-2])
animals = ["cat","dog",["fish","shark",["rat","duck",["donkey",["cow","monkey"]]]]]
print(animals[-1][-1][-2])
print(animals[2][2][2][0])
print(animals[-1][-1][-1][-1])
print(animals)
print(animals[2][1])
print(animals[2][2][2][1][0])
print(type(animals))
print(animals[2][2][2][1][1])
name = "Alice"
print("Hello " + name)
name = "John"
print("My name is  " + name)

my_name = "Belinda"
my_school = "St.George"
my_best_subject = "Mathematics"
print("My name is, " + my_name + " I study at "
 + my_school + " and I like " + my_best_subject)
num1 = 10
num2 = 5
total = num1 + num2
print(total)
#lists continued
myStuff.append(1000)
# for specifying the position where i want my added value to be.
myStuff.insert(1,1000)
print(myStuff)
# if want to remove a value from the list , variable name.pop(index of the value i want to pop out) or variable name.remove(the value you want to remove)
myStuff.pop()
print(myStuff)
#a list is a mutable data type(can be changed)
#tuple is like a list it takes on more than one value of any kind and are identified by paranthesis.
my_tuple=(1,2,3,4,9)
print(my_tuple[4])
#tuple items are ordered , unchangeable and allow duplicate values.
my_own = ("Belinda",1,2,3,4,5,1,2,3,4,5)
print(my_own)
# my_tuple.append(10)
#tuple is  immutable(can not be changed)
my_name = ("Belinda",1,2,3,4,(5,6,7,8))
print(my_name[5][3])
#mapping is collections of values that are identified by their own or custom keys e.g.
car = {"name":"benz","model":"2026","color":"Black"}
print(type(car))
#mappings are used to store data values in key:value pairs and are identified by braces.
print(car.keys())
print(car.values())
#below we are updating our dictionary using the same key
car["name"] = "hyundai"
#below i'm accessing all values in a dictionary
print(car.values())
#dictionary items are ordered, changeable(mutable) and do not allow duplicates
print(car["name"])
#if we want one value we target it by using their keys
#set is an unordered unique values and it is mutable . it doesnot accept duplicates , it prints one.
#set items are mutable.
my_things = {10,20,20,10,20}
print(my_things)
my_things.add(50)
print(my_things)
my_things.discard(10)
print(my_things)
set1 = {1,2,3,4}
set2 = {3,4,5,6}
# intersection
print(set1 & set2)
#union
print(set1 | set2)
#difference: elements of set1 without those ones appearing in set2
print(set1 - set2)
#symetric difference: elements in either set but not in both
print(set1 ^ set2)
#prints elements appearing in set1 but not set2 plus those appearing in set2 but not set1
#boolean:is a data type that has two possible values and represents true or false.
print( 5 > 3 )
print( 2 > 10)
