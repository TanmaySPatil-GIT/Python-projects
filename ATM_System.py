accounts={
    1234:10000,
    1098:20000,
    9999:50000
}
current_pin=None
attempts=3
login_success=False

def ATM_MENU(choices):
    global accounts,current_pin

    match choices:
        case 1:
            print("Your balance is:",accounts[current_pin])
        case 2:
            amount=int(input("Enter the amount to deposit"))
            if amount>0:
                accounts[current_pin]+=amount
                print("Deposited Successfully!")
                print("Updated Balance:",accounts[current_pin])
        case 3:
            amount=int(input("Enter amount to withdraw:"))
            if amount<=0:
                print("Invalid withdrawal amount")
            elif amount>accounts[current_pin]:
                print("Insufficient Balance")
            else:
                accounts[current_pin]-=amount
                print("Please collect your cash")
                print("Remaining balance:",accounts[current_pin])
        case 4:
            print("Thank you!")
            return False
        case _:
            print("Invalid choice")
            
    return True
            

while(attempts>0):
    n=int(input("Enter your pin:"))

    if n in accounts:
        current_pin=n
        print("\nLogin succesful")
        login_success=True
        break
    else:
        attempts-=1
        print(f"Attempts remaining : {attempts}")

if not login_success:
        print("Your account is blocked!")
else:
        while True:
            print("\n----ATM MENU----")
            print("1.Check Balance")
            print("2.Deposit Money")
            print("3.Withdraw Money")
            print("4.Exit")
            choices=int(input("Enter the choice:"))
            run=ATM_MENU(choices)
            if run==False:
              break


