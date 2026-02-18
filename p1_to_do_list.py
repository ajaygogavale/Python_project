# to do list using Dict

tasks=[]  #store tasks in list

while True:
    print("\n ==== To do List ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Exit")

    choice= input("Enter your choice (1-4)  : ")
   
    if choice=="1":
         # Add a new task
        desc=input(" Enter task: ")
        task={"description":desc, "completed":False}
        tasks.append(task)
        print("Task added!")

    elif choice=="2":
        # show all tasks
        if not tasks:
            print("NO tasks yet.")
        else:
            for i,task in enumerate(tasks,1):
                status="Done" if task["completed"] else "Not Done"
                print(f"{i}.{task['description']}-{status}")

    elif choice=="3":
        # mark a task as completed
        if not tasks:
            print("No tasks available")
        else:
            for i,task in enumerate(tasks,1):
                status="Done" if task["completed"] else "Not done"
                print(f"{i}.{task['description']}-{status}")
            num=int(input("Enter a task number to mark as done: "))
            if 1<=num<=len(tasks):
                tasks[num-1]["completed"]=True
                print("Task marked as completed!")
            else:
                print("Invalid task number")
    
    elif choice =="4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")





