#Expense Tracker Project 

expensesList = []     #list of expenses in form of dictionary
print("Welcome TO Expense Tracker : Ye app tumhare paison ka post-mortem karta hai.")

while True:
    print("====MENU====")
    print("1. ADD EXPENSE")
    print("2. VIEW ALL EXPENSE")
    print("3. VIEW TOTAL EXPENSE")
    print("4. EXIT")

    choice = int(input("Please Enter Your Choice : "))

#1. add expense
    if(choice ==1):
        date= input("What day did you spend? ")
        category= input("Type Of Spend Food, Cloths, Etc.: ")
        description= input("MORE Detail: ")
        amount= float(input("Enter The Amount: ").replace(",",""))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount,
        }

        expensesList.append(expense)
        print(" \n Exepense is added Succesfully")

#2. VIEW ALL EXPENSES

    elif(choice == 2):
        if(len(expensesList)==0 ):
            print("NO EXPENSE ADDED. GO AND SPEND SOME MONEY💰")
        else:
            print("===== HERE IS YOUR EXPENSE =====")
            count= 1
            for eachkharcha in expensesList:
                print(f"Expence number {count} -> {eachkharcha['date']}, {eachkharcha['category']}, {eachkharcha['description']}, {eachkharcha['amount'] }")
                count= count+1

#3. view total expenses
    elif(choice == 3):
        total= 0
        for eachkharch in expensesList:
            total = total + eachkharch["amount"]

        print("\n TOTAL EXPENSE = ", total)

#4. exit
    elif(choice == 4):
        print("aapka shukriya tung tung ")
        break

    else:
        print("INVALID only b/w 1 to 4 TRY AGAIN")

