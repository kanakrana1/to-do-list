def show_menu():
    print("\n --- To-Do List--- ")
    print("1.View task")
    print("2.Add task")
    print("3.Mark task as complete")
    print("4.Delete a task")
    print("5.Exit")
def view_tasks(tasks):
    if not tasks:
        print("No tasks yet")
        return
    for i, (task,done) in enumerate (tasks):
        status="[✅]" if done else "[]"
        print(f"{i+1}.{status}.{task}")
def add_tasks(tasks):
    task = input("Enter any task")
    tasks.append((task,False))
    print("Task added!")
def mark_complete(tasks):
    view_tasks(tasks)
    try:
        index=int(input("Enter task number to mark completed"))
        task, _ = tasks[index]
        tasks[index]=(task,True)
        print("Task marked as completed!")
    except(ValueError, IndexError):
        print("Invalid input")    

def delete_tasks(tasks):
    view_tasks(tasks)
    try:
        index=int(input("Enter task number to delete from the list"))
        tasks.pop(index)
        print("Task deleted")
    except(ValueError, IndexError):
        print("Invalid input")
def main():
    tasks=[]
    while True:
        show_menu()
        choice=int(input("Choose an option from menu bar:"))
        if choice==1:
            view_tasks(tasks)
        elif choice==2:
            add_tasks(tasks)
        elif choice==3:
            mark_complete(tasks)
        elif choice==4:
            delete_tasks(tasks)
        elif choice==5:
            print("Exit")
        else:
            print("Invalid choice. Please try again later") 
if __name__=="__main__":
    main()
