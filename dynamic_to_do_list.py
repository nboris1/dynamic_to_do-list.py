import os

# Ensures the file is saved in the exact same folder as your script
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "to-do_list.txt")



to_do = [

]

try: 
    with open(file_path,"r") as file:
        to_do = [line.strip() for line in file.readlines()]
except FileNotFoundError:
    print("No existing task file found. starting fresh!")

print("================================")
print(" Here are your current Task" )
print("================================")
for index, task in enumerate(to_do,start=1):
    print(f"{index}.{task}")

while True:
    try:
        user_choice = input("type 'ADD' , 'VIEW' , 'SAVE' 'REMOVE' or  'EXIT' to perform task: ").lower().strip()
    except ValueError:
        print("invslid input!")
        continue
    if "add" in user_choice:

        new_task = input("input a task!: ") 
        to_do.append(new_task)
        print(f"Added task: {new_task}")
    elif "view" in user_choice:
        if not to_do:
            print("your to do list is empty!")
        else:
            print("\nyour current task :")
            for index, task in enumerate(to_do,start=1):
                print(f"{index}. {task}")

    elif "save" in user_choice:
        if not to_do:
            print("no task to save")
        else:
            with open(file_path, "w") as file:
                for task in to_do:
                    file.write(f"{task}\n")
            print("Task saved to-do_list.txt file. Goodbye!!")
            break
    elif  "remove" in user_choice:
        if not to_do:
            print("list is empty")
        else:
            print("\nyour current task :")
            for index, task in enumerate(to_do,start=1):
                print(f"{index}. {task}")
            try:
                del_value = int(input("enter number to delete:"))-1
                if 0 <= del_value <= len(to_do):
                    task_del = to_do.pop(del_value)
                    print(f"Success! {task_del} Removed")
                else:
                    print("invalid task number")

                with open(file_path, "w") as file:                           
                    for task in to_do:
                        file.write(f"{task}\n")
                continue
            except ValueError:
                    print("incorect input. check again")
                

    elif "exit" in user_choice:
        print("Goodbye!")
        break

    else:
        print("invalid input!, try again ")
    


