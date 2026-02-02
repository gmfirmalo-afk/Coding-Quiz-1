slots = input()
inventory = {}
for i in range (int(slots)):
    item = input()
    a = item.split()
    itemName = a[0]
    if itemName in inventory:
        inventory[itemName] = inventory[itemName]+1
        print(inventory)
    else:
        counter = 1
        inventory[itemName] = counter
        print(inventory)
for x in inventory:
    print ( x + " " +str(inventory[x]))