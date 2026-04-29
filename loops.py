# loops are mechanism of how to instruct a computer to repeatedly (iterate) perform something until a certain condition is met and it's false.
# This is a for loop.
# for loop runs through a sequence(like a list,string,). you use it when you know how many times to repeat.
for number in range(10):
    print(number)
my_list = [10,20,30,40,50,60]
# we are picking values from the list using a for loop
for item in my_list:
    print(item)
for number in range(20):
    if number % 2 == 0:
        print(number)

for number in range(20):
    if number % 2 != 0:
        print(number)

        
# loop is  memory monster means it consumes alot of memory. looping is done in the RAM .  In python we have a for and while loop.
# while loop is an indefinate loop

# While loop keeps running as long as the conditon is true. You use when you don't know exactly how many times a loop should.
#A while loop keeps running again and again until the condition becomes false.while= as long as
i = 1
while i < 6:
    print(i)
    i += 1
# With Break statement we can stop the loop evenif the condition is true.
# Exit the loop when i is 3

i = 1
while i < 6:
    print(i)
    if i == 3:
        break
    i += 1
# With continue you skip over the iteration or repetition
# continue iteration if x is 3
x = 1
while x < 6:
    x += 1
    if x == 3:
        continue
    print(x)

     
 






