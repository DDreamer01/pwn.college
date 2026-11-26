balance = int(input("Balance: "))
withdrawal = int(input("Widthdraw: "))

if withdrawal > balance:
    print("Error: Insufficient funds")
else:
    if withdrawal < 0:
        print("Error: Withdraw amount must be positive")
    else:
        if withdrawal % 20 != 0:
            print("Error: Withdraw amount must be a multiple of 20")
        else:
            print("New balance: ", balance - withdrawal)
