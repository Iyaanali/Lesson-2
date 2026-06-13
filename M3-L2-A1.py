# tip the waiter
def tip(bill, perc):
    p = bill*perc/100
    total = bill + p
    print("The tip is ", p)
tip(250, 20)