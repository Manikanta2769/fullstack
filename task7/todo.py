tasks = []

def show_menu():
    print("1. Add Task  2. View Tasks  3. Exit")

if __name__ == "__main__":
    show_menu()

def view_tasks():
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")
