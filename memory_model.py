#VIRTUAL RAM
import os
import json
import sys
Password = 8246
#Need to do hashing, but also pointers to store
File_Name = "Virtual RAM"

#RAM reset option
if os.path.exists(File_Name):
    entered_pin = input("Want to reset memory? (Y or N) \n")
    tries = 1
    while entered_pin == 'Y':
        entered_pin = input("Enter Password: \n")
        entered_pin = int(entered_pin)
        if entered_pin == Password:
            os.remove(File_Name)
            print("Memory Reset")
            break
        else:
            if tries < 3:
                print("Wrong Password!")
                tries += 1
                entered_pin = input("Want to try again? (Y or N) \n")
            else:
                print("Too many attempts failed")
                sys.exit()



if os.path.exists(File_Name):
    with open(File_Name, "r") as file:
        data = json.load(file)
        Storage = data["Storage"]
        RAM = data["RAM"]
        Pointer = data["Pointer"]   
        freeslots = data["freeslots"]


else:
    Storage = [0 for x in range(200)]
    RAM = [0 for x in range(200)]
    freeslots = []
    item = []
    mod = len(RAM)
    Pointer = 0
    choice = input("Want to store something? (Y or N) \n")
    while choice == 'Y':
        user_num = input("What number to add?\n")
        user_num = int(user_num)
        item.append(user_num)
        choice = input("Want to store something else? (Y or N) \n")
    else:
        if not os.path.exists(File_Name) and not item:
            print("No saved memory and no items added. Exiting...")
            sys.exit()

         
    
#encoding into RAM and storage
    for x in item:
        if freeslots:
            val = freeslots.pop(0)
        else:
            val = Pointer
            Pointer += 1
        hash = abs(x) * 31 + 5
        slot = hash % mod
        while RAM[slot] != 0:
            slot = (slot+1) % mod
        RAM[slot] = hash, val
        Storage[val] = x



#now retreival fucntion
# so given item, needs to first calculate hash, go to slot, retrieve pointer 
mod = len(RAM)
ANS = input("Want to search the RAM? (Y or N) \n")
while ANS == 'Y':
    target = input("What are we searching for?\n")
    target = int(target)
    hash = abs(target) * 31 + 5
    slot = hash % mod
    while RAM[slot] != 0:
        if RAM[slot][0] == hash and target == Storage[RAM[slot][1]]:
            print(f"{target} is here")
            break
        slot = (slot+1) % mod
    else:
        print(f"{target} not here")
        ans = input("Do you want to add? (Y or N) \n")
        if ans == 'Y':
            if freeslots:
                val = freeslots.pop(0)
            else:
                val = Pointer
                Pointer += 1
            while RAM[slot] != 0:
                slot = (slot + 1) % mod
            RAM[slot] = hash, val
            Storage[val] = target
            print("Added!")
    ANS = input("Want to search the RAM again? (Y or N) \n")


# delete function, focus on pointer, need to store free pointers for future items, 

# want to delete something??? here is what is stored currently prints storage if yes but I want it to compress storage
delete_choice = input("Want to delete something? (Y or N)? \n")
while delete_choice == 'Y': 

    delete_num = input(f"What do you want to delete? \n{Storage[:Pointer]} \n")
    delete_num = int(delete_num)
    hash = abs(delete_num) * 31 + 5
    slot = hash % mod
    while RAM[slot] != 0:
        if RAM[slot][0] == hash and delete_num == Storage[RAM[slot][1]]:
            freeslots.append(RAM[slot][1])
            Storage[RAM[slot][1]]= 0
            RAM[slot] = 0
            print("Deleted")
            break
        slot = (slot + 1) % mod 
    else:
        print("Number not found :(")
    print(f"{Storage[:Pointer]}")
    delete_choice = input("Want to delete something else? (Y or N) \n")

    # if i wanna delete something from storage: IT WILL 1st, FIND HASH AND POINTER 2nd, STORE POINTER IN FREE SLOTS, 3rd Mark THE RESPECTIVE SLOT IN STORAGE as 0



print("Saved")

with open(File_Name, "w") as file:
    json.dump({"Storage" : Storage, "RAM" : RAM, "Pointer" : Pointer, "freeslots" : freeslots}, file)



        

    
