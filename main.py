from database import Database

class TodoApp:
    def __init__(self):
        self.db = Database()

    def show_menu(self):
        print("\n=== Todo App ===")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark complete")
        print("4. Delete task")
        print("5. Exit")
        return input("Choose option: ").strip()

    def add_task(self):
        title = input("Task title: ").strip()
        description = input("Description (optional): ").strip()
        due_date = input("Due date (optional, YYYY-MM-DD): ").strip()
        
        task_id = self.db.add_task(title, description or None, due_date or None)
        print(f"✓ Task added with ID {task_id}")

    def list_tasks(self):
        tasks = self.db.get_all_tasks()
        if not tasks:
            print("No tasks found")
            return
        
        print("\n=== Tasks ===")
        for task in tasks:
            print(task)

    def mark_complete(self):
        try:
            task_id = int(input("Task ID: "))
            self.db.mark_complete(task_id)
            print("✓ Task marked as complete")
        except ValueError:
            print("Invalid ID")

    def delete_task(self):
        try:
            task_id = int(input("Task ID to delete: "))
            self.db.delete_task(task_id)
            print("✓ Task deleted")
        except ValueError:
            print("Invalid ID")

    def run(self):
        while True:
            choice = self.show_menu()
            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.list_tasks()
            elif choice == "3":
                self.mark_complete()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid option")

if __name__ == "__main__":
    app = TodoApp()
    app.run()
