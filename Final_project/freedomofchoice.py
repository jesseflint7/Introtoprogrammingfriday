inventory={}
try:
    with open("Final_project/inventory.txt","r") as file:
        for line in file:
            if line.strip().endswith(":"):
                category=line.strip().replace(":","")
                inventory[category]=[]
            elif line.strip():
                item, quantity=line.strip().split(":")
                inventory[category].append((item.strip(), int(quantity.strip())))
except FileNotFoundError:
    print("Inventory file not found. Starting with empty inventory.")
while True:
    choice=input("What would you like to do with the inventory? (check, add, remove, change, save) type reset at any point to bring you back to this question: ").lower()
    if choice=="reset":
        continue
    elif choice=="check":
        categories =", ".join(inventory.keys())
        category=input(f"What category would you like to check? {categories}: ").strip().title()
        if category in inventory:
            print(f"Inventory for {category}:")
            for item, quantity in inventory[category]:
                print(f"{item}: {quantity}")
        else:
            print("That category is not in the inventory.")
    elif choice=="add":
        cat_or_item=input("Would you like to add a category or an item? (category/item): ").lower()
        if cat_or_item=="category":
            new_cat=input("What category would you like to add? ").title()
            if new_cat in inventory:
                print("That category already exists.")
            else:
                inventory[new_cat]=[]
                print(f"{new_cat} has been added.")
        elif cat_or_item=="item":
            print(list(inventory.keys()))
            item_cat=input("What category would you like to add to? ").title()
            if item_cat in inventory:
                item_name=input("What is the name of the item you would like to add? ").title()
                item_quantity=int(input("What is the quantity of the item you would like to add? "))
                inventory[item_cat].append((item_name, item_quantity))
                print(f"{item_name} has been added to {item_cat}.")
            else:
                print("That category does not exist.")
    elif choice=="remove":
        cat_or_item=input("Would you like to remove a category or an item? (category/item): ").lower()
        if cat_or_item=="category":
            rem_cat=input("What category would you like to remove? ").title()
            if rem_cat in inventory:
                del inventory[rem_cat]
                print(f"{rem_cat} has been removed.")
            else:
                print("That category does not exist.")
        elif cat_or_item=="item":
            print(list(inventory.keys()))
            item_cat=input("What category would you like to remove from? ").title()
            if item_cat not in inventory:
                print("That category does not exist.")
            else:
                print(inventory[item_cat])
                rem_item=input("What item would you like to remove? ").title()
                if rem_item in [item for item, _ in inventory[item_cat]]:
                    inventory[item_cat].remove((rem_item, next(quantity for item, quantity in inventory[item_cat] if item==rem_item)))
                    print(f"{rem_item} has been removed from {item_cat}.")
    elif choice=="change":
        print(list(inventory.keys()))
        item_cat=input("What category would you like to change an item in? ").title()
        if item_cat in inventory:
            print(inventory[item_cat])
            cha_item=input("What item do you want to change the quantity of? ").title()
            if cha_item in [item for item, _ in inventory[item_cat]]:
                new_qua=int(input("What is the new quantity? "))
                inventory[item_cat].remove((cha_item, next(quantity for item, quantity in inventory[item_cat] if item == cha_item)))
                inventory[item_cat].append((cha_item, new_qua))
                print(f"The quantity of {cha_item} in {item_cat} has been changed to {new_qua}.")
            else:
                print("That item does not exist.")
        else:
            print("That category does not exist.")
    elif choice=="save":
        with open("Final_project/inventory.txt","w") as file:
            for category in inventory:
                file.write(f"{category}:\n")
                for item, quantity in inventory[category]:
                    file.write(f"{item}: {quantity}\n")
        print("Inventory has been saved to inventory.txt.")