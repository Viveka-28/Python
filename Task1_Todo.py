class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False      
    def mark_completed(self):
        self.completed = True

tasks={}
id_counter=1
while True:
    print("\nTo-Do List Application")
    print("1.Add Task" "\t" "2.Mark Task as Completed" "\t" "3.View Tasks" "\t" "4.Exit")   
    choice=input("Enter your choice:") 

    if choice=="1":
        description=input("Enter task description:")
        task=Task(description)
        tasks[id_counter]=task
        print(f"Task added with ID {id_counter}")
        id_counter+=1  

    elif choice=="2":
        task_id=int(input("Enter task ID to mark as completed:"))
        if task_id in tasks:
            tasks[task_id].mark_completed()
            print("Task marked as completed")
        else:
            print("Invalid task ID") 

    elif choice=="3":
        if not tasks:
            print("No tasks to display")
        else:
            for tid,task in tasks.items():
                status = "Done" if task.completed else "Pending"
                print(f"ID:{tid},{task.description},Status:{status}") 

    elif choice=="4":
        print("Exit")
        break     
    
    else:
        print("Invalid choice")
