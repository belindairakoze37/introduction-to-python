# we are importing add.py file to sub.py file
import add
# we are invoking a function add from a file add.
print(add.add(20,50))
# we are invoking a function div from a file add
print(add.div(80,40))
print(add.modulus(10,20))
print(add.floor(40,20))
# when invoking a function you say print(name of the imported file.name of fuction(arguments))