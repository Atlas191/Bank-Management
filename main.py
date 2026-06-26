import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data =[]
    try:
        if Path(database).exists():
            with open(database,'r') as fs:
                data = json.load(fs)
        else:
            print("no such file found!")
    except Exception as err:
        print(f"An exception occured as {err}")
    
    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @classmethod
    def __accountgenerate(cls):
        aplha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits, k=5)
        id = aplha + num
        random.shuffle(id)
        return "".join(id)
    
    def createaccount(self):
        info ={
            "name" : input("Enter your name: "),
            "age" : int(input("Enter your age: ")),
            "email": input("Enter you vaid email address: "),
            "Pin" : int(input("Enter your 6 digit Pin: ")),
            "accountNo.": Bank.__accountgenerate(),
            "Balance" : 0

        }

        if info['age']<18 or len(str(info['Pin'])) !=6:
            print("Sorry your account cannot be created")
        else:
            print("account created successfully")
        
        for i in info:
            print(f"{i}, {info[i]}")
        
        Bank.data.append(info)
        Bank.__update()
    
    def depositmoney(self):
        accnumber = input("Enter your account number: ")
        upin = int(input("Enter your pin: "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['Pin'] == upin]

        if not userdata :
            print("No such account")
        
        else:
            amount = int(input("Enter the amount less than 10K you want to deposit: "))

            if amount >10000 or amount <0:
                print("Sorry cannot deposit the amount")
            else:
                userdata[0]['Balance'] +=amount
                Bank.__update()
                print("Amount deposited successfully")


    def withdraw(self):
        accnumber = input("Enter your account number: ")
        upin = int(input("Enter your pin: "))

        userdata = [i for i in Bank.data if i['accountNo.']==accnumber and i['Pin']==upin]

        if not userdata:
            print("No such account")
        else:
            amount=int(input("Enter the amount you want to withdraw"))

            if userdata[0]['Balance']<amount:
                print("You don't have sufficient balance")
            else:
                userdata[0]['Balance']-=amount
                Bank.__update()
                print("Amount withdraw successfully")
    
    def updateDetails(self):
        accnumber = input("Enter your account number: ")
        upin = int(input("Enter your pin: "))

        userdata = [i for i in Bank.data if i['accountNo.']==accnumber and i['Pin']==upin]

        if userdata == False:
            print("No such account")
        else:
            print("You can only update your name,email and pin")
            print("Fill the details for change or leave it empty if no change")
        
        newdata ={
            "name": input("Enter the new name or leave blank"),
            "email": input("Enter the new email or leave blank"),
            "Pin": int(input("Enter the new Pin or leave blank"))
        }
        if newdata['name']=="":
            newdata['name']=userdata[0]['name']
        if newdata['email']=="":
            newdata['email']=userdata[0]['email']
        if newdata['Pin']=="":
            newdata['Pin']=userdata[0]['Pin']
        
        newdata['age'] = userdata[0]['age']
        newdata['accountNo.'] = userdata[0]['accountNo.']
        newdata['Balance'] = userdata[0]['Balance']

        if type(newdata['Pin'])==str:
            newdata["Pin"]==int(newdata["Pin"])
        
        for i in newdata:
           if newdata[i] == userdata[0][i]:
               continue
           else:
               userdata[0][i]=newdata[i]

        Bank.__update()
        print("Details updated successfully")

    def showDetails(self):

        accnumber = input("Enter your account number: ")
        upin = int(input("Enter your pin: "))

        userdata =[i for i in Bank.data if i['accountNo.']==accnumber and i['Pin']==upin]

        # print(r"Your details are \n\n\n\ ")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def Deleteacc(self):
        accnumber = input("Enter your account number: ")
        upin = int(input("Enter your pin: "))

        userdata = [i for i in Bank.data if i['accountNo.']==accnumber and i['Pin']==upin]

        if userdata == False:
            print("No such account")
        else:
            check = input("Enter y if you want to delete your account or enter n ")
            if check == 'n' or check == 'N':
                print('Bypassed')
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully ")
                Bank.__update()

if __name__ == "__main__":
    user = Bank()
    print("press 1 for creating an account")
    print("press 2 for Depositing money in your account")
    print("press 3 for withdrawing money from your account")
    print("press 4 for updating your account")
    print("press 5 for details")
    print("press 6 for deleting your account")

    check = int(input("Enter your response: "))

    if check ==1:
        user.createaccount()

    if check ==2:
        user.depositmoney()

    if check == 3:
        user.withdraw()

    if check == 4:
        user.updateDetails()

    if check == 5:
        user.showDetails()

    if check == 6:
        user.Deleteacc()