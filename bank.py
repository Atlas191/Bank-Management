import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    # ---------- LOAD DATA ----------
    if Path(database).exists():
        with open(database, "r") as fs:
            try:
                data = json.load(fs)
            except:
                data = []

    # ---------- SAVE DATA ----------
    @classmethod
    def _update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    # ---------- ACCOUNT GENERATOR ----------
    @classmethod
    def _generate_account(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=5)
        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)

    # ---------- FIND USER ----------
    @classmethod
    def find_user(cls, accnumber, upin):
        # Be forgiving of input: strip whitespace and stray quotes that users
        # often copy along with the account number / PIN.
        accnumber = str(accnumber).strip().strip('"').strip("'")
        upin = str(upin).strip().strip('"').strip("'")

        if not accnumber or not upin.isdigit():
            return None

        return next(
            (i for i in cls.data
             if i["accountNo."] == accnumber and int(i["Pin"]) == int(upin)),
            None
        )

    # ---------- CREATE ----------
    def create(self, name, age, email, pin):

        if age < 18 or len(str(pin)) != 6:
            return False, "Invalid age or PIN"

        info = {
            "name": name,
            "age": age,
            "email": email,
            "Pin": int(pin),
            "accountNo.": Bank._generate_account(),
            "Balance": 0
        }

        Bank.data.append(info)
        Bank._update()
        return True, info

    # ---------- DEPOSIT ----------
    def deposit(self, acc, pin, amount):
        user = Bank.find_user(acc, pin)

        if not user:
            return False, "No such account"

        if amount <= 0 or amount > 10000:
            return False, "Invalid amount"

        user["Balance"] += amount
        Bank._update()
        return True, "Deposit successful"

    # ---------- WITHDRAW ----------
    def withdraw(self, acc, pin, amount):
        user = Bank.find_user(acc, pin)

        if not user:
            return False, "No such account"

        if user["Balance"] < amount:
            return False, "Insufficient balance"

        user["Balance"] -= amount
        Bank._update()
        return True, "Withdraw successful"

    # ---------- UPDATE ----------
    def update(self, acc, pin, name=None, email=None, newpin=None):
        user = Bank.find_user(acc, pin)

        if not user:
            return False, "No such account"

        if name:
            user["name"] = name
        if email:
            user["email"] = email
        if newpin:
            user["Pin"] = int(newpin)

        Bank._update()
        return True, "Details updated"

    # ---------- DELETE ----------
    def delete(self, acc, pin):
        user = Bank.find_user(acc, pin)

        if not user:
            return False, "No such account"

        Bank.data.remove(user)
        Bank._update()
        return True, "Account deleted"

    # ---------- SHOW ----------
    def show(self, acc, pin):
        user = Bank.find_user(acc, pin)
        return user