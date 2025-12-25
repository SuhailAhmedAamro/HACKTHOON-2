"""
Complete TODO List Application - Single File
Run karne ke liye: python todo.py
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
import uuid
import os


@dataclass
class Task:
    """Todo task data model"""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str = ""
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)


class TodoManager:
    """TODO list manager"""

    def __init__(self):
        self.tasks: List[Task] = []
        self.task_counter = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add new task"""
        if not title.strip():
            raise ValueError("Title required hai!")

        task = Task(
            id=str(self.task_counter),
            title=title.strip(),
            description=description.strip()
        )
        self.tasks.append(task)
        self.task_counter += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return sorted(self.tasks, key=lambda t: t.created_at, reverse=True)

    def get_pending_tasks(self) -> List[Task]:
        """Get pending tasks only"""
        return [t for t in self.get_all_tasks() if not t.completed]

    def get_completed_tasks(self) -> List[Task]:
        """Get completed tasks only"""
        return [t for t in self.get_all_tasks() if t.completed]

    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """Get task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id: str) -> bool:
        """Mark task as completed"""
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def delete_task(self, task_id: str) -> bool:
        """Delete task"""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def update_task(self, task_id: str, title: str = None, description: str = None) -> bool:
        """Update task"""
        task = self.get_task_by_id(task_id)
        if task:
            if title:
                task.title = title.strip()
            if description is not None:
                task.description = description.strip()
            return True
        return False


def clear_screen():
    """Clear console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print application header"""
    print("=" * 70)
    print(" " * 20 + "TODO LIST APPLICATION")
    print("=" * 70)
    print()


def print_table(tasks: List[Task], title: str = "Tasks"):
    """Print tasks in table format"""
    if not tasks:
        print(f"\n[INFO] Koi {title.lower()} nahi hai.\n")
        return

    print(f"\n{'='*70}")
    print(f"{title.center(70)}")
    print(f"{'='*70}")
    print(f"{'ID':<5} {'Title':<30} {'Status':<12} {'Created':<20}")
    print("-" * 70)

    for task in tasks:
        status = "[DONE]" if task.completed else "[PENDING]"
        created = task.created_at.strftime("%Y-%m-%d %H:%M")
        title_display = task.title[:27] + "..." if len(task.title) > 30 else task.title
        print(f"{task.id:<5} {title_display:<30} {status:<12} {created:<20}")

    print("-" * 70)

    total = len(tasks)
    pending = sum(1 for t in tasks if not t.completed)
    completed = sum(1 for t in tasks if t.completed)
    print(f"Total: {total} | Pending: {pending} | Completed: {completed}")
    print("=" * 70)
    print()


def print_task_details(task: Task):
    """Print detailed task information"""
    print("\n" + "=" * 70)
    print("TASK DETAILS".center(70))
    print("=" * 70)
    print(f"ID:          {task.id}")
    print(f"Title:       {task.title}")
    print(f"Description: {task.description or '(No description)'}")
    print(f"Status:      {'COMPLETED' if task.completed else 'PENDING'}")
    print(f"Created:     {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    print()


def show_menu():
    """Display main menu"""
    print("\n" + "-" * 70)
    print("MENU OPTIONS:")
    print("-" * 70)
    print("  1. Add New Task")
    print("  2. View All Tasks")
    print("  3. View Pending Tasks")
    print("  4. View Completed Tasks")
    print("  5. View Task Details")
    print("  6. Complete Task")
    print("  7. Update Task")
    print("  8. Delete Task")
    print("  9. Clear Screen")
    print("  0. Exit")
    print("-" * 70)


def add_task_menu(manager: TodoManager):
    """Add task menu"""
    print("\n" + "-" * 70)
    print("ADD NEW TASK")
    print("-" * 70)

    title = input("Task Title: ").strip()
    if not title:
        print("\n[ERROR] Title zaruri hai!")
        return

    description = input("Description (optional): ").strip()

    try:
        task = manager.add_task(title, description)
        print(f"\n[SUCCESS] Task add ho gaya! (ID: {task.id})")
    except ValueError as e:
        print(f"\n[ERROR] {e}")


def complete_task_menu(manager: TodoManager):
    """Complete task menu"""
    print("\n" + "-" * 70)
    print("COMPLETE TASK")
    print("-" * 70)

    # Show pending tasks first
    pending = manager.get_pending_tasks()
    if not pending:
        print("\n[INFO] Koi pending task nahi hai!")
        return

    print_table(pending, "Pending Tasks")

    task_id = input("Task ID enter karein: ").strip()

    if manager.complete_task(task_id):
        print(f"\n[SUCCESS] Task completed! (ID: {task_id})")
    else:
        print(f"\n[ERROR] Task nahi mila (ID: {task_id})")


def delete_task_menu(manager: TodoManager):
    """Delete task menu"""
    print("\n" + "-" * 70)
    print("DELETE TASK")
    print("-" * 70)

    # Show all tasks first
    print_table(manager.get_all_tasks(), "All Tasks")

    task_id = input("Delete karne ke liye Task ID enter karein: ").strip()

    task = manager.get_task_by_id(task_id)
    if not task:
        print(f"\n[ERROR] Task nahi mila (ID: {task_id})")
        return

    # Show task details
    print_task_details(task)

    confirm = input("Confirm delete? (y/n): ").strip().lower()

    if confirm == 'y':
        if manager.delete_task(task_id):
            print(f"\n[SUCCESS] Task delete ho gaya! (ID: {task_id})")
        else:
            print(f"\n[ERROR] Task delete nahi hua")
    else:
        print("\n[INFO] Delete cancel ho gaya")


def view_task_details_menu(manager: TodoManager):
    """View task details menu"""
    print("\n" + "-" * 70)
    print("VIEW TASK DETAILS")
    print("-" * 70)

    task_id = input("Task ID enter karein: ").strip()

    task = manager.get_task_by_id(task_id)
    if task:
        print_task_details(task)
    else:
        print(f"\n[ERROR] Task nahi mila (ID: {task_id})")


def update_task_menu(manager: TodoManager):
    """Update task menu"""
    print("\n" + "-" * 70)
    print("UPDATE TASK")
    print("-" * 70)

    # Show all tasks first
    print_table(manager.get_all_tasks(), "All Tasks")

    task_id = input("Update karne ke liye Task ID enter karein: ").strip()

    task = manager.get_task_by_id(task_id)
    if not task:
        print(f"\n[ERROR] Task nahi mila (ID: {task_id})")
        return

    print(f"\nCurrent Title: {task.title}")
    new_title = input("New Title (Enter to skip): ").strip()

    print(f"Current Description: {task.description or '(None)'}")
    new_desc = input("New Description (Enter to skip): ").strip()

    if new_title or new_desc:
        if manager.update_task(task_id, new_title or None, new_desc if new_desc else None):
            print(f"\n[SUCCESS] Task update ho gaya! (ID: {task_id})")
        else:
            print(f"\n[ERROR] Task update nahi hua")
    else:
        print("\n[INFO] Koi changes nahi kiye")


def main():
    """Main application loop"""
    manager = TodoManager()

    # Add some sample tasks for demo
    manager.add_task("Sample Task 1", "Yeh aik sample task hai")
    manager.add_task("Sample Task 2", "Testing ke liye")
    manager.add_task("Sample Task 3", "Demo purpose")

    clear_screen()
    print_header()

    print("[INFO] Welcome to TODO List Application!")
    print("[INFO] 3 sample tasks add kiye gaye hain demo ke liye.")

    while True:
        show_menu()

        choice = input("\nOption select karein (0-9): ").strip()

        if choice == '1':
            add_task_menu(manager)

        elif choice == '2':
            print_table(manager.get_all_tasks(), "All Tasks")

        elif choice == '3':
            print_table(manager.get_pending_tasks(), "Pending Tasks")

        elif choice == '4':
            print_table(manager.get_completed_tasks(), "Completed Tasks")

        elif choice == '5':
            view_task_details_menu(manager)

        elif choice == '6':
            complete_task_menu(manager)

        elif choice == '7':
            update_task_menu(manager)

        elif choice == '8':
            delete_task_menu(manager)

        elif choice == '9':
            clear_screen()
            print_header()

        elif choice == '0':
            print("\n" + "=" * 70)
            print("Thank you for using TODO List Application!".center(70))
            print("=" * 70)
            break

        else:
            print("\n[ERROR] Invalid option! 0-9 mein se select karein.")

        # Wait for user to see the output
        if choice != '9':  # Don't wait after clear screen
            input("\n[Press Enter to continue...]")


if __name__ == "__main__":
    main()
