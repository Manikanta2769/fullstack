tasks = []

def show_menu():
    print("1. Add Task  2. View Tasks  3. Exit")

if __name__ == "__main__":
    show_menu()

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")
