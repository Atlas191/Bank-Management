import streamlit as st
from bank import Bank

bank = Bank()

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Choose Option",
    ["Create Account", "Deposit", "Withdraw", "Update", "Show Details", "Delete"]
)

# ---------------- CREATE ----------------
if menu == "Create Account":

    name = st.text_input("Name")
    age = st.number_input("Age", step=1)
    email = st.text_input("Email")
    pin = st.text_input("6 Digit PIN")

    if st.button("Create"):
        ok, res = bank.create(name, int(age), email, pin)
        if ok:
            st.success("Account Created!")
            st.json(res)
        else:
            st.error(res)

# ---------------- DEPOSIT ----------------
elif menu == "Deposit":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN")
    amount = st.number_input("Amount")

    if st.button("Deposit"):
        ok, msg = bank.deposit(acc, pin, amount)
        st.success(msg) if ok else st.error(msg)

# ---------------- WITHDRAW ----------------
elif menu == "Withdraw":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN")
    amount = st.number_input("Amount")

    if st.button("Withdraw"):
        ok, msg = bank.withdraw(acc, pin, amount)
        st.success(msg) if ok else st.error(msg)

# ---------------- UPDATE ----------------
elif menu == "Update":

    acc = st.text_input("Account Number")
    pin = st.text_input("Current PIN")

    newname = st.text_input("New Name")
    newemail = st.text_input("New Email")
    newpin = st.text_input("New PIN")

    if st.button("Update"):
        ok, msg = bank.update(acc, pin, newname, newemail, newpin)
        st.success(msg) if ok else st.error(msg)

# ---------------- SHOW ----------------
elif menu == "Show Details":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN")

    if st.button("Show"):
        user = bank.show(acc, pin)
        if user:
            st.json(user)
        else:
            st.error("No such account")

# ---------------- DELETE ----------------
elif menu == "Delete":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN")

    if st.button("Delete"):
        ok, msg = bank.delete(acc, pin)
        st.success(msg) if ok else st.error(msg)

# ---------------- FOOTER WARNING ----------------
st.divider()
st.warning(
    "⚠️ **Important:** Please remember your **Account Number** and **PIN**. "
    "They are required for every transaction and **cannot be recovered if lost.** "
    "Never share your PIN with anyone."
)