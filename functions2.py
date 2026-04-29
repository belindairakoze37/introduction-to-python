#categories of functions
#user defined/ custom functions
#These are functions we create on our own
def add():
    num1, num2 = 20, 30
    print(num1 + num2)
add()

#pre-defined / inbuilt function are functions that come with python so we don't need to define them we just call them up on to execute

# in both categories a function can be a static or dynamic one.
# static functions are functions that will always give the same values wheneven called up on eg int(),float(),str()
# the typical static functions are pop(),append()
#  function is static because it has no parameters in the paranthesis and they don't expect arguments.
# dynamic functions
# a function is dynamic because it has parameters in the paranthesis and they expect arguments.This is why it gives different results basing on the inputs you give it.
def sub(num1, num2):
    print(num1 - num2)

sub(20,30)
sub(50,10)
# dynamic functions are functions that will give you different results whenever you call them  basing on  the different values you give them.
# define dynamic function basing on mathematical operations
# This is the multiplication dynamic function 
def mult(num1 , num2):
    print(num1 * num2)

mult(10,20)
mult(30,40)
# This is the division dynamic function
def div(num1 , num2):
    print(num1 / num2)

div(40,20)
div(60,30)
# This is the floor division dynamic function
def floor(num1 , num2):
    print(num1 // num2)

floor(80,40)
floor(50,20)
# This is a modolus function
def modulus(num1, num2):
    print(num1 % num2)

modulus(20,30)
modulus(40,20)



