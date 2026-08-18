account_balance= 5000
withdrawal_amount=int(input("Enter Amount"))
if withdrawal_amount <=5000:
    new_balance=account_balance-withdrawal_amount
    print("Withdrawal Successfully")
    print("Your Remaining Balance",new_balance)
if new_balance<=500:
    print("Low Balance")
else:
    print("Insufficient Balance")

