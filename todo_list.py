class TodoList:
    def __init__(self):
        self.todos = []

    def add_task(self, task):
        todo = {'task': task, 'completed': False}
        self.todos.append(todo)
        return f"Added: {task}"

    def complete_task(self, index):
        if 0 <= index < len(self.todos):
            self.todos[index]['completed'] = True
            return f"Completed: {self.todos[index]['task']}"
        return "Invalid task index"

    def remove_task(self, index):
        if 0 <= index < len(self.todos):
            removed = self.todos.pop(index)
            return f"Removed: {removed['task']}"
        return "Invalid task index"

    def list_tasks(self):
        if not self.todos:
            return "No tasks in the list"
        result = []
        for i, todo in enumerate(self.todos):
            status = "✓" if todo['completed'] else "○"
            result.append(f"{i}. [{status}] {todo['task']}")
        return '\n'.join(result)

    def get_pending_tasks(self):
        return [todo['task'] for todo in self.todos if not todo['completed']]

if __name__ == "__main__":
    todo = TodoList()

    print("Creating sample todo list...")
    todo.add_task("Write documentation")
    todo.add_task("Fix bug in login")
    todo.add_task("Update dependencies")
    todo.add_task("Write unit tests")

    print("\nInitial todo list:")
    print(todo.list_tasks())

    todo.complete_task(1)
    todo.complete_task(3)

    print("\nAfter completing some tasks:")
    print(todo.list_tasks())

    print(f"\nPending tasks: {todo.get_pending_tasks()}")