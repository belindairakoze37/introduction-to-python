#Write down steps each with a statement/ code examples on how to create functions that can calculate someone’s Net pay after tax. 
# let's say that someone's gross income is two million(2000000)
#Gross income is the total amount of money you earn before anything is deducted.
#this function stores and returns the gross salary
# we use return because it makes the function reusable and more professional.
def salary():
    return 2000000
# Let's say that the tax rate is 25 percent.This function will calculate tax from the salary.Where tax is 25 percent of the gross salary 
def tax():
    return salary() * 0.25
# this function is for calculating the net pay where we substract taxes from the gross income .
#Net pay is the amount of money you actually receive after all deductions have been taken from your salary.
def netPay():
    return salary() - tax()
# Here we are calling all the three functions and display results.
print("Gross salary",salary())
print("Taxes",tax())
print("Net Pay",netPay())

