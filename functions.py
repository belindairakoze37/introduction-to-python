# A function is a reusable  named , block of code that performs a specific task when you call up on it.
# a function is not created but it is defined
# a function is  called in a lame's language but technically it is invoked.
# A function is identified by paranthesis followed by full colon.
# A function name for the block of code below is add
def add():
    num1,num2 = 20,10
    print(num1 + num2)
add()
# A function will be ignored by the computer until it is being called up on accordingly. 
# we call a function by it's name 
# Functions are self-contained. any variable within the function can't be accessed outside of that function e.g
# num3 10
# def my_stuff():
#     num1, num2 = 30,50
# my_stuff()

# print(num1)

#This function prints even number
def even():
    for number in range(10):
        if number % 2 == 0:
            print(number)
#I am calling a function even above to be executed
even()
#this function prints odd numbers
def odd():
    for number in range(10):
        if number % 2 != 0:
            print(number)
odd()

#otherwise, the variables in a function are private or local to only the function
def my_input():
    name = input("please enter your name")
    print(name)
my_input()