class InsufficientBalanceError(Exception):
    pass


balance = 5000


def withdraw(amount):

    global balance

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance.")

    balance = balance - amount

    print("Withdrawal successful.")
    print("Remaining Balance:", balance)


try:
    withdraw(2000)
    withdraw(4000)

except InsufficientBalanceError as e:
    print("Error:", e)