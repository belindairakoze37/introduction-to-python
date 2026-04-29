#get the input from the user
name = input("please input your name from here")
age = input("please enter your age from here")
print(age)
print(name)
# age will be considered as a string 
print(type(age))
# Type casting is the process of converting a value from one datatype into another datatype accordingly.
int(age)
conv_age = int(age)
print(conv_age)
print(int(age))
print(type(int(age)))
# or you can use other option
salary = int(input("please enter your salary"))
print(salary)
print(type(salary))
# in your groups design and implement a python code that can be used to determine a grade input by the user. capture user's name , age , school, program and the subject for the grade. And these are the conditions:
# anyone who has from 0 to 60 ,it's a pass
#from 60 to 75 ,it's good
#from 75 to 85, it's excellent
#above 85 , it's exceptional