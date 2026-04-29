#an operator is a symbol or a character or a word that tells a computer what to do with a value.
#they help us calculate , compare or combine things.
#an operand is what an operator works up on eg any value
#six categories of operators in python
#arithmetic operators(mathematical)
#assignment operators
#comparison operators 
#logical operators 
#special operators
#bit-wise operators
#arithmetic operators are operators used to perform common mathematical operations
#additional
num1, num2 = 10, 20
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
#this gives you a real meaning of division in math and it's always a float
print(num1 / num2)
#floor division
# ignores the numbers after a decimal place and gives you an integer
print(num1 // num2)
#exponetial/power: get the value of num1 and power it with the value of num2
print(num1 ** num2)
#gives the reminder of value of num1 divided by the value of num2. and the reminder should be an integer not floats
#it's called modulo operator
print(num1 % num2)
#assignment operators are operators used to assign values to a variable.
name = "Belinda"
#additional assignment 
num1 += 2
print(num1)
#get the previous/recent value of num1 plus 2
# here we are assigning new values to num1
num1 -= 2
print(num1)
num1 *= 2
print(num1)
num1 /= 2
print(num1)
num1 //= 2
print(num1)
# all mathematical operators can be used for assignment
# comparison operator are operators used to compare two values.
print(num1 == num2) # ==(equal to)
print(num1 != num2) # != means not equal
print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)
#logical operators are operators used to combine conditional statements.
print((num1 < num2) and (num2 > num1)) # confirm that num1<num2 and num2>num1, for 'and'  both conditions must be true for the answer to be true
print((num1 > num2) or (num2 > num1)) # for 'or', one of conditions should be true for the answer to be true
print(not True)
print(not False)
#special operators(identity and membership)
#identity operators (is and is not), 
print(num1 is not num2)
print(num1 is num2)
#membership (in and not in)
name = "Belinda"
print("l" in name)
print("x" not in name)
      #flow control
#flow control in python simply means how your program/ system decides what to do next based on the conditions or loops.
# if : runs/executes the code only if all conditions are true.
#else:runs/executes the code if none of the above conditions are true
# for conditional statements , the computer prints true answers only.
#examples of a block of code : if, elif,else. and is identified by full colon.
age = 20
if age >= 20:
    print("you are an adult")
else:
    print("you are young")
if age < 20:
    print("you are an adult")
else:
    print("you are young")
score = 70
if score >= 70:
    print("Distinction")
elif score >= 65:
    print("credit")
else:
    print("fail")
score = 85
if score >= 90:
    print("you got an A")
elif score >= 80:
    print("you got a B")
elif score >= 70:
    print("you got a C")
else:
    print("you need to study a bit more")
# how a computer interprets
# is 85 >= 90?(skip A )
# is 85 >= 80? yes (print "you got a B")
# stop though 85 is also >= 70, the computer doesn't care
# it already found its match and finished the task
# the computer only runs if the condition is true


    
   
 

