import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                content = fs.read().strip()
                if content:
                    data = json.loads(content)
                else:
                    data = []
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An exception occurred as {err}")

    @staticmethod
    def update():
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __updat(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))

    @classmethod
    def __accountgenerate(cls):
        alph = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)

        id = alph + num + spchar
        random.shuffle(id)

        return "".join(id)

    def Createaccount(self):
        info = {
            "Name": input("Tell your name :- "),
            "Age": int(input("Input your age :- ")),
            "Email": input("Input your email :- "),
            "Pin": int(input("Input your pin :- ")),
            "AccountNo:-": Bank.__accountgenerate(),
            "Balance:-": 0
        }

        if info['Age'] < 18 or len(str(info['Pin'])) != 4:
            print("Sorry you cannot create your account")
        else:
            print("Account has been created successfully")

            for i in info:
                print(f"{i} : {info[i]}")

            print("Please note down your account number")

            Bank.data.append(info)
            Bank.update()

    def Depositmoney(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo:-'] == accnumber and i['Pin'] == pin
        ]

        if not userdata:
            print("Sorry no data found")
        else:
            amount = int(input("How much you want to deposit: "))

            if amount > 10000 or amount <= 0:
                print("Sorry the amount should be between 1 and 10000")
            else:
                userdata[0]['Balance:-'] += amount
                Bank.__updat()
                print("Amount deposited successfully")

    def Withdraw(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo:-'] == accnumber and i['Pin'] == pin
        ]

        if not userdata:
            print("Sorry no data found")
        else:
            amount = int(input("How much you want to withdraw: "))

            if amount <= 0:
                print("Invalid amount")

            elif userdata[0]['Balance:-'] < amount:
                print("Sorry insufficient balance")

            else:
                userdata[0]['Balance:-'] -= amount
                Bank.__updat()
                print("Amount withdrawn successfully")

    def showdetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin as well: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo:-'] == accnumber and i['Pin'] == pin
        ]

        if not userdata:
            print("No such user found")
            return

        print("\nYour information:\n")

        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin as well: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo:-'] == accnumber and i['Pin'] == pin
        ]

        if not userdata:
            print("No such user found")
        else:
            print("You cannot change the age, account number, balance")
            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "Name": input("Please tell your name or press Enter: "),
                "Email": input("Please tell your new Email or press Enter to skip: "),
                "Pin": input("Enter new pin or press Enter to skip: ")
            }

            if newdata["Name"] == "":
                newdata["Name"] = userdata[0]["Name"]

            if newdata["Email"] == "":
                newdata["Email"] = userdata[0]["Email"]

            if newdata["Pin"] == "":
                newdata["Pin"] = userdata[0]["Pin"]
            else:
                newdata["Pin"] = int(newdata["Pin"])

            newdata["Age"] = userdata[0]["Age"]
            newdata["AccountNo:-"] = userdata[0]["AccountNo:-"]
            newdata["Balance:-"] = userdata[0]["Balance:-"]

            for i in newdata:
                userdata[0][i] = newdata[i]

            Bank.__updat()
            print("Details updated successfully")


user = Bank()

print("Press 1 for creating an account")
print("Press 2 for deposit money in the bank")
print("Press 3 for withdrawing the money")
print("Press 4 for details")
print("Press 5 for updating the details")
print("Press 6 for deleting the account")

check = int(input("Tell your response :- "))

if check == 1:
    user.Createaccount()

elif check == 2:
    user.Depositmoney()

elif check == 3:
    user.Withdraw()

elif check == 4:
    user.showdetails()

elif check == 5:
    user.updatedetails()

elif check == 6:
    print("Delete account function not implemented yet.")

else:
    print("Invalid choice.")