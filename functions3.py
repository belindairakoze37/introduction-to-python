#Functions communicate with one another
def salary():
    # return  makes this value accessible to any other function or anyone who wants it.
    # when we are sharing the value 1000000 to the function tax, we use return.
    return 1000000
    stuff = 300000
    # you  return once in a function.
#the return statement is the end of execution, so stuff will not be executed because it has come after return statement
def tax():
    return salary() * 0.3
print(tax())

def expense():
    print(salary() - tax())
expense()
#expense will not be returned because it just displays the net income.
"""
Return is used to send a value back from a function.
think of a function like a machine:
you give it something(input),
it processes it,
then gives you the result back.
First scenario
def add():
    return 5 + 3

result = add()
print(result)
8
Here, return sends 8 back to where the function was called.
Second scenario
def add():
    print(5 + 3)

result = add()
print(result)
8
None
Why None?

Because the function did not return anything
It only printed.
"""
# parameter is the variable inside the function.
# number of (parameter)  is called parameter list
# values to the parameters are callled arguments.
