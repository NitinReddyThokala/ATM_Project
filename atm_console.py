pin=2637
balance=10000
acc_no=123456
history=[]
print('----Welcome to our Bank----')
login_pin=int(input('Enter your Pin : '))
if login_pin==pin:
    print('\nLogin Successful')
    while True:
        print('1.Check your Account Number')
        print('2.Check Balance')
        print('3.Deposit Money')
        print('4.Withdraw Money')
        print('5.Transaction History')
        print('6.Exit')
        option=int(input('\nPlease choose any option : '))
        if option==1:
            print('Your Account Number is : ',acc_no)
        elif option==2:
            print('Your Balance is : ',balance)
        elif option==3:
            amount_input=int(input('Enter the amount you want to deposit :'))
            history.append(f'Account Balance:{balance}\nDeposited amount:{amount_input}')
            balance+=amount_input
            print('Your Current Balance is : ',balance)
        elif option==4:
            withdraw_amount=int(input('Enter the amount you want to withdraw : '))
            if withdraw_amount<=balance:
                history.append(f'Account Balance:{balance}\nWithdrawn amount is:{withdraw_amount}')
                balance-=withdraw_amount
                print('Your Current Balance is : ',balance)
            else:
                print('Insufficient Funds.')
        elif option==5:
            print('--Transaction History--')
            if history:
                for i in history:
                    print(i)
            else:
                print('No Transaction History.')
        elif option==6:
            print('Exit')
            break
        else:
            print('Please choose a valid Option.')
    print('Thank you for using our Bank.')
else:
    print('Incorrect Pin.')
    

