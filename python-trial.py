# welcome message
def mobile_money():
    print("Welcome to Mobile Money")  
mobile_money()
#option
def choice():
    print("1.Send Money ")
    print("2.Buy Airtime")
    print("3.Check Balance")
choice()
# if, elif,else
# choice input for the user
choice = int(input("Please enter your choice: "))
if choice == 1:
    print("Send Money")
    phone_number = int(input("please enter your phone number e.g 077: "))
    print(phone_number)
    amount = int(input("Please enter your amount :")) 
if amount > 50000:
    print("insufficient funds")
else:
    print(f"you have sent {amount} to {phone_number}")

elif choice == 2:
     print("Buy Airtime")
     airtime_amount= int(input("Please enter amount"))
if amount < 500:
    print("minimum airtime is 500")
else:
    print("airtime purchase successful")

elif choice == 3:
     print("Check Balance")
else:
    print("invalid option")
# send money

#Buy Airtime
# amount = int(input("Please enter amount"))
if choice == 2:
    