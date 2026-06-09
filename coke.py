amount_due = 50
while amount_due > 0:
    print("Amount Due:", amount_due)
    Insert_coin = int(input("Insert Coin: "))
    if Insert_coin in [5,10,25]:
        amount_due -= Insert_coin
if amount_due < 0:
    print("Change Owed:", abs(amount_due))
else:
    print("Change Owed: 0")
