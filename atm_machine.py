class Atm:
    #constructor
    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.menu()
        print("main execute ho gaya")

    def menu(self):
        user_input = input(""" hi how can i help you??
        1. press 1 to create pin
        2. press 2 to chnage pin
        3. press 3 to check balance
        4. press 4 to withdraw 
        5. anything else to exit
           -----""")

        if user_input == '1':
            #create pin
            self.create_pin()
        elif user_input =='2':
            #chnage pin
            self.change_pin()
            pass
        elif user_input =='3':
            #check balance
            self.check_balance()
            pass
        elif user_input == '4':
            #withdraw
            self.withdraw()
            pass
        else:
            exit()

    def create_pin(self):
        user_pin = input("enter your pin : ")
        self.pin = user_pin

        user_balance = int(input("enter your balance :"))
        self.balance = user_balance

        print("your pin and balance is set successfully")
        self.menu()

    def change_pin(self):
        old_pin = input("enter your old pin :")
        self.old_pin = old_pin
        if old_pin == self.pin:
            #let him/her enter the new pin
            new_pin = input("enter the new pin :")
            self.pin = new_pin
            print("your pin is changed successfully")
        
        else:
            print("both pins are different..so you can't change the pin")
        self.menu()

    def check_balance(self):
        user_pin = input("enter your pin :")

        if user_pin == self.pin:
            print(f"your balance is {self.balance}")
        else:
            print("wrong pin!!!")

        self.menu()

    def withdraw(self):
        user_pin = input("enetr the pin : ")
        if user_pin == self.pin:
            amount = int(input("enetr the amount you want to withdraw : "))
            if amount <= self.balance:
                self.balance = self.balance - amount
                print(f"please collect your cash {amount}")
                
            
            else:
                print("insufficient balance")

        else:
            print("wrong pin!!!") 
        
        self.menu()


obj = Atm()

