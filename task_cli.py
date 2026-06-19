#!/usr/bin/env python3

import sys
import json
import os
from datetime import datetime

class TaskTracker:
    
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error: loading {e}")
                return []
        return []
    
    def save_tasks(self):
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.tasks, f, indent=2)
        except IOError as e:
            print(f"Error: saving {e}")
            sys.exit(1)
    
    def next_task_id(self):
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1
    
    def find_task_by_id(self,task_id):
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None
    
    def add_task(self, description):
        if not description.strip():
            print("Error: Description cannot be empty.")
            return False 
        task = {
            'id' : self.next_task_id(),
            'description' : description,
            'status' : 'todo',
            'created_at' : datetime.now().isoformat(),
            'updated_at' : datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()

        print(f"Task added with ID : {task['id']}")
        return True
    
    def list_tasks(self, status: str = None):  # type: ignore
        if not self.tasks:
            print(f"No tasks found.")
            return
        for task in self.tasks:
            if status is None or task['status'] == status:
                print(f"ID: {task['id']} | description: {task['description']} | status: {task['status']}")
        
    def delete_task(self,task_id):
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        self.tasks.remove(task)
        self.save_tasks()
        print(f"Task with ID {task_id} deleted.")
        return True

    def update_task(self, task_id, new_description):
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        if not new_description.strip():
            print("Error: Description cannot be empty.")
            return False
        task['description'] = new_description
        task['updated_at'] = datetime.now().isoformat()
        self.save_tasks()
        print(f"Task with ID {task_id} updated.")
        return True

    def mark_task(self, task_id, status):
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        if not status in ['todo', 'in-progress', 'done']:
            print(f"Error: Invalid status '{status}'. Valid statuses are: todo, in-progress, done.")
            return False
        task['status'] = status
        task['updated_at'] = datetime.now().isoformat()
        self.save_tasks()
        print(f"Task with ID {task_id} marked as {status}.")
        return True

    def find_task(self, task_id):
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        print(f"ID: {task['id']} | description: {task['description']} | status: {task['status']}")
        return True
    

def main():
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)
    
    tracker = TaskTracker()
    command = sys.argv[1]
    
    try:
        if command == 'add':
            if len(sys.argv) < 3:
                print("Error: 'add' requires a description.")
                print_usage()
                sys.exit(1)
            description = ' '.join(sys.argv[2:])
            tracker.add_task(description)
        
        elif command == 'update':
            if len(sys.argv) < 4:
                print("Error: 'update' requires an ID and a new description.")
                print_usage()
                sys.exit(1)
            try:
                task_id = int(sys.argv[2])
                new_description = ' '.join(sys.argv[3:])
                tracker.update_task(task_id, new_description)
            except ValueError:
                print("Error: Task ID must be a number.")
                sys.exit(1)
        
        elif command == 'delete':
            if len(sys.argv) < 3:
                print("Error: 'delete' requires a task ID.")
                print_usage()
                sys.exit(1)
            try:
                task_id = int(sys.argv[2])
                tracker.delete_task(task_id)
            except ValueError:
                print("Error: Task ID must be a number.")
                sys.exit(1)
        
        elif command == 'mark-in-progress':
            if len(sys.argv) < 3:
                print("Error: 'mark-in-progress' requires a task ID.")
                print_usage()
                sys.exit(1)
            try:
                task_id = int(sys.argv[2])
                tracker.mark_task(task_id, 'in-progress')
            except ValueError:
                print("Error: Task ID must be a number.")
                sys.exit(1)
        
        elif command == 'mark-done':
            if len(sys.argv) < 3:
                print("Error: 'mark-done' requires a task ID.")
                print_usage()
                sys.exit(1)
            try:
                task_id = int(sys.argv[2])
                tracker.mark_task(task_id, 'done')
            except ValueError:
                print("Error: Task ID must be a number.")
                sys.exit(1)
        
        elif command == 'list':
            if len(sys.argv) == 2:
                tracker.list_tasks()
            elif len(sys.argv) == 3:
                status_arg = sys.argv[2]
                if status_arg == 'done':
                    tracker.list_tasks('done')
                elif status_arg == 'todo':
                    tracker.list_tasks('todo')
                elif status_arg == 'in-progress':
                    tracker.list_tasks('in-progress')
                else:
                    print(f"Error: Unknown status filter '{status_arg}'.")
                    print("Valid filters: done, todo, in-progress")
                    sys.exit(1)
            else:
                print("Error: 'list' takes at most one optional argument.")
                print_usage()
                sys.exit(1)
        
        elif command == 'find':
            if len(sys.argv) < 3:
                print("Error: 'find' requires a task ID.")
                print_usage()
                sys.exit(1)
            try:
                task_id = int(sys.argv[2])
                tracker.find_task(task_id)
            except ValueError:
                print("Error: Task ID must be a number.")
                sys.exit(1)
        
        else:
            print(f"Error: Unknown command '{command}'.")
            print_usage()
            sys.exit(1)
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


def print_usage():
    usage = """
Task Tracker CLI 

task-cli <command> [arguments]

Commands:
  add <description>           Add a new task
  update <id> <description>   Update an existing task
  delete <id>                 Delete a task
  mark-in-progress <id>       Mark a task as in progress
  mark-done <id>              Mark a task as done
  find <id>                   Find and display a specific task
  list [status]               List tasks (optionally filter by status)
                              Statuses: todo, in-progress, done

Tasks are stored in 'tasks.json' in the current directory.
    """
    print(usage)


if __name__ == '__main__':
    main()
