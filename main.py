import sqlite3

def main():
    connection = sqlite3.connect('accounts.db')
    cursor = connection.cursor()
    on = True


    print('Welcome to The Banking Manger!')
    while(on):
        floatRoundFixer(cursor)
        print('What would you like to do')
        print('(1) Create New Account')
        print('(2) Deposite')
        print('(3) Withdraw')
        print('(4) Check Balance')
        print('(5) List Accounts')
        print('(6) Exit')
        answer = input('Enter: ')
        print('')
        if(answer == '1'):
            createAccount(cursor)
        elif(answer == '2'):
            deposite(cursor)
        elif(answer == '3'):
            withdraw(cursor)
        elif(answer == '4'):
            checkBalance(cursor)
        elif(answer == '5'):
            listAccounts(cursor)
        elif(answer == '6'):
            print('Goodbye!')
            on = False
        else:
            print('Please insert a number 1-6')
        print('')

def createAccount(cursor):
    print('Create New Account')
    while(True):
        accountName = input('Please insert the new accounts name: ')
        taken = cursor.execute("SELECT * FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()
        if(len(taken) > 0):
            print(f'{accountName} is taken')
        else:
            break
    initialDepo = input('Please insert an initial deposit: ')
    try:
        initialDepo = float(initialDepo)
        initialDepo *= 100
        initialDepo = int(initialDepo)
        initialDepo = float(initialDepo)
        initialDepo /= 100
    except ValueError:
        initialDepo = 0
    answer = input(f'Create account {accountName} with ${initialDepo} amount? (y/n) ')
    if(answer == 'y'):
        cursor.execute("INSERT INTO bankAccounts (name, balance) VALUES (?,?)",
            (accountName, initialDepo))
        print('Account Created')
    else:
        print('Canceling')


def deposite(cursor):
    print('Deposite')
    accountName = input('Please insert the name of the account you would like to deposite money into: ')
    isThere = cursor.execute("SELECT * FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()
    if(len(isThere) > 0):
        while(True):
            amount = input('How much would you like to deposit: ')
            try:
                amount = float(amount)
                amount *= 100
                amount = int(amount)
                amount = float(amount)
                amount /= 100
                if(amount > 0):
                   break
                else:
                    print('Please insert a number greater than 0')
            except ValueError:
                print('Please insert a number greater than 0')
        answer = input(f'Deposit {amount} into {accountName}? (y/n) ')
        if(answer == 'y'):
            temp_amount = amount
            amount += float(cursor.execute("SELECT balance FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()[0][0])
            temp_id = cursor.execute("SELECT id FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()[0][0]
            cursor.execute("UPDATE bankAccounts SET balance = ? WHERE name = ?", (amount,accountName))
            cursor.execute("INSERT INTO transactions (account_id, account_name, amount) VALUES (?,?,?)",
                           (temp_id, accountName, temp_amount))
            print('Deposite Completed')
        else:
            print('Canceling')
    else:
        print(f'Account {accountName} not found')

def withdraw(cursor):
    print('Withdraw')
    accountName = input('Please insert the name of the account you would like to Withdraw money from: ')
    isThere = cursor.execute("SELECT * FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()
    if(len(isThere) > 0):
        while(True):
            amount = input('How much would you like to Withdraw: ')
            try:
                amount = float(amount)
                amount *= 100
                amount = int(amount)
                amount = float(amount)
                amount /= 100
                balanceInAccount = float(cursor.execute("SELECT balance FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()[0][0])
                if(amount <= 0):
                    print('Please insert a number greater than 0')
                elif(amount <= balanceInAccount):
                    break
                else:
                    print('Not enough money in account')
            except ValueError:
                print('Please insert a number greater than 0')
        answer = input(f'Withdraw {amount} from {accountName}? (y/n) ')
        if(answer == 'y'):
            temp_amount = amount
            amount -= float(cursor.execute("SELECT balance FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()[0][0])
            amount = abs(amount)
            temp_id = cursor.execute("SELECT id FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()[0][0]
            cursor.execute("UPDATE bankAccounts SET balance = ? WHERE name = ?", (amount,accountName))
            cursor.execute("INSERT INTO transactions (account_id, account_name, amount) VALUES (?,?,?)",
                           (temp_id, accountName, temp_amount))
            print('Withdraw Completed')
        else:
            print('Canceling')
    else:
        print(f'Account {accountName} not found')

def checkBalance(cursor):
    print('Check Balance')
    accountName = input('Please insert the name of the account you would like to check: ')
    isThere = cursor.execute("SELECT * FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()
    if(len(isThere) > 0):
        balanceInAccount = float(cursor.execute("SELECT balance FROM bankAccounts WHERE name = ?", (accountName,)).fetchall()[0][0])
        print(f'Account {accountName} has a balance of {balanceInAccount}')
    else:
        print(f'Account {accountName} not found')

def listAccounts(cursor):
    print('List Accounts')
    allAccounts = cursor.execute("SELECT * FROM bankAccounts")
    print("Accounts:")
    for row in allAccounts:
        print(row)

def floatRoundFixer(cursor):
    allAccounts = cursor.execute("SELECT * FROM bankAccounts")
    for i in allAccounts:
        round(i[2], 2)
        

if __name__ == "__main__":
    main()
