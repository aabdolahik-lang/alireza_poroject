print("=" * 50)
print("   MODIRIAT-e VAZAYEF   ")
print("=" * 50)
print()
tasks = []
while True:
    print("-" * 40)
    print("1. Ezafe kardan task")
    print("2. Namayesh list tasks ")
    print("3. Hazf Tash")
    print("4. Khoroj")
    print("-" * 40)
    choice = input("Entekhab shoma az menu:")
    if choice == "1":
        task_name = input("name task ra vared konid: ")
        tasks.append(task_name)
        print(f"Task '{task_name}' ba movafaghiat ezafe shod!")
    elif choice == "2":
        if not tasks:
            print("Hich taski vojud nadarad!")
        else:
            print("\n--- LIST TASKS ---")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
    elif choice == "3":
        if not tasks:
            print("hich taski vojud nadarad")
        else:
            print("\n--- LIST TASK ---")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
            try:
                task_index = int(input("shomare task mored nazar ra vared konid: "))
                removed_task = tasks.pop(task_index - 1)
                print(f"Task '{removed_task}' ba movafaghiat hazf shod!")
            except (ValueError, IndexError):
                print("Error: Lotfan yek shomare motabar vared konid!")
    elif choice == "4":
        print("khoroj az barname...")
        break
    else:
        print("Error: Lotfan yek gozine motabar entekhab konid!!!")
    print()