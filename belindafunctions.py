'''
We defined a dynamic function called tests holding two parameters , test1 and test2.
This function will help us to get information from the user.
'''
def tests(test1, test2):
	# Here we are telling a computer or system to confirm whether test1 is equal  to test2.
	if test1 == test2:
		#if the above condition is true , return test1.Means that send back test1 to the function.
		#returning test1 is making this variable shareable in that ,we can use it in another function
		return test1
	else:
		#if the above condition is not true, return test2 . Means that send back test2 to the function 
		# returning test2 is making this variable shareable in that we can use it in another function
		return test2
#prompt that allows the user to enter their marks for test1 and test2 in the system and convert the inputs  into integer.
test1 = int(input('Please enter Marks for test one: '))
test2 = int(input('Please enter Marks for test two: '))

'''
we defined a dynamic function called courseWrk holding one parameter called cswork
This function will help us calculate the average testsCswork and the final courseworkmarks.
'''
def courseWrk(cswork):
	#we are assigning a variable testsMark with the operand of tests(test1,test2)
	testsMark = tests(test1,test2)
	# we are trying to calculate the average of the testCswork where we add cswork with testsMark and then ,divide the result by two.
	avgtestsCswork = (cswork + testsMark)/2
	#we are trying to calculate the final coursework marks by getting the average testsCswork and multiply it with 40%.
	fnltestsCswork = avgtestsCswork * (40/100)
	#we are displaying the result of fnltestsCswork
	print('..............................')
	#we are displaying the message that shows what the fultestsCswork is.
	print('your final coursework marks is: ', fnltestsCswork)
	print('..............................')
# Prompt that allows the user to input their course work marks in the system and convert the inputs  into integer.
cswork = int(input('Please enter your course work Marks: '))
#we are invoking the function to execute the instructions.
courseWrk(cswork)