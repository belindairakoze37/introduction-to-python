# welcome message
def mobile_money():
    print("Welcome to Mobile Money")  
mobile_money()
#options
def option():
    print("1.Send Money ")
    print("2.Buy Airtime")
    print("3.Check Balance")
option()
#end_session
def end_session():
    user_input = int(input( "Enter 0 to go back to the main menu or X to end :"))
    if user_input == 0:
       option()
# send money      
def send_money():
    phone_number = int(input("please enter your phone number e.g 077: "))
    if choice_option == 1:
        print(phone_number)
    amount = int(input("Please enter your amount :")) 
    if amount > 50000:
        print("insufficient funds")
    else:
        print(f"you have sent {amount} to {phone_number}")
        end_session()
# buy_airtime
def buy_airtime():
   airtime = int(input("Please enter amount of airtime :"))
   if choice_option == 2:
    if airtime < 500:
      print("Minimum amount is 500")
    else:
        print("Airtime purchased successful")
        end_session()
# check balance 
def check_balance():
    if choice_option == 3:
        print("Your balance is 50,000ugx")
        end_session()
choice_option = int(input("Please enter your choice :"))
if choice_option == 1:
    send_money()
elif choice_option == 2:
     buy_airtime()
elif choice_option == 3:
     check_balance()
else:
    print("invalid option")


