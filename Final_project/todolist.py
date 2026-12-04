list={}
try:
    with open("Final_project/list.txt","r") as file:
        for line in file:
            item=line
            list[item]=[]
except FileNotFoundError:
    print("File not found, starting with a new list.")
while True:
    choice=input("What would you like to do with your list? (read, add, remove, change, save) ").lower
    if choice=="read":
        print(item)
    elif choice=="add":
        new_item=input("What item would you like to add ")
        if new_item in list:
            print("That item already exist")
        else:
            list[new_item]=[]
            print(f"{new_item} has been added.")