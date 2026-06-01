tasks = []
while True:
    print("\n1. Add Task")
    print("\n1.View Task")
    print("\n1.Exit")
    choice = input("Enter choice:")
    if choice == "i":
        task = input("Enter task:")
        task.append(task)
    elif choice == "2":
        print("\nYour Tasks:")
        
        if len(tasks)== 0:
            print("No Tasks Found")
        else:
            for t in tasks:
                print("-",t)
    elif choice == "3":
            print("program closed")
            break