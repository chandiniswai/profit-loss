# write a program to check for profit or loss
cost=int(input("enter cost price:"))
sell=int(input("enter selling price:"))
if sell > cost:
    p=sell-cost
    print ("total profit:$",p)
else:
    l= cost-sell
    print("you would lose:$",l)