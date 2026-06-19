# Task Tracker CLI

A simple command-line application to track and manage your tasks. Tasks are stored in a JSON file, making it easy to view and version control your task list.

## Features

- ✅ Add new tasks
- ✅ Update existing tasks
- ✅ Delete tasks
- ✅ Mark tasks as in-progress or done
- ✅ List all tasks
- ✅ Filter tasks by status (todo, in-progress, done)
- ✅ Find specific tasks
- ✅ Persistent storage in JSON format
- ✅ Automatic timestamps for creation and updates
- ✅ Error handling and validation

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Navigate to the Task Tracker CLI directory:

```bash
cd "Task Tracker CLI"
```

2. Make the script executable (Linux/macOS):

```bash
chmod +x task_cli.py
```

## Usage

### Running the Application

**On Windows:**

```bash
python task_cli.py <command> [arguments]
```

**On Linux/macOS:**

```bash
./task_cli.py <command> [arguments]
```

Or use Python directly:

```bash
python3 task_cli.py <command> [arguments]
```

### Commands

#### 1. Add a Task

Add a new task to your task list.

```bash
python task_cli.py add "Buy groceries"
python task_cli.py add "Prepare presentation for meeting"
```

**Output:**

```
Task added with ID : 1
```

#### 2. Update a Task

Update the description of an existing task.

```bash
python task_cli.py update 1 "Buy groceries and cook dinner"
```

**Output:**

```
Task with ID 1 updated.
```

#### 3. Delete a Task

Remove a task from your list.

```bash
python task_cli.py delete 1
```

**Output:**

```
Task with ID 1 deleted.
```

#### 4. Mark Task as In-Progress

Mark a task as currently being worked on.

```bash
python task_cli.py mark-in-progress 1
```

**Output:**

```
Task with ID 1 marked as in-progress.
```

#### 5. Mark Task as Done

Mark a task as completed.

```bash
python task_cli.py mark-done 1
```

**Output:**

```
Task with ID 1 marked as done.
```

#### 6. Find a Task

Find and display a specific task by its ID.

```bash
python task_cli.py find 1
```

**Output:**

```
ID: 1 | description: Buy groceries | status: todo
```

#### 7. List All Tasks

Display all tasks in your list.

```bash
python task_cli.py list
```

**Output:**

```
ID: 1 | description: Buy groceries | status: todo
ID: 2 | description: Prepare presentation for meeting | status: in-progress
```

#### 8. List Tasks by Status

Display tasks filtered by their status.

```bash
# Show only completed tasks
python task_cli.py list done

# Show only tasks not yet started
python task_cli.py list todo

# Show only in-progress tasks
python task_cli.py list in-progress
```

## Task Properties

Each task in the JSON file contains the following properties:

```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "todo",
  "created_at": "2026-06-19T10:30:45.123456",
  "updated_at": "2026-06-19T10:30:45.123456"
}
```

- **id**: A unique identifier for the task (auto-generated)
- **description**: The task description provided by the user
- **status**: Current status of the task (`todo`, `in-progress`, or `done`)
- **created_at**: ISO 8601 timestamp when the task was created
- **updated_at**: ISO 8601 timestamp when the task was last modified

## JSON File Format

Tasks are stored in `tasks.json` in the same directory as the script. The file is automatically created when you add your first task.

Example `tasks.json`:

```json
[
  {
    "id": 1,
    "description": "Buy groceries",
    "status": "done",
    "created_at": "2026-06-19T10:30:45.123456",
    "updated_at": "2026-06-19T11:45:30.654321"
  },
  {
    "id": 2,
    "description": "Prepare presentation",
    "status": "in-progress",
    "created_at": "2026-06-19T10:31:20.654321",
    "updated_at": "2026-06-19T10:32:10.987654"
  },
  {
    "id": 3,
    "description": "Call the dentist",
    "status": "todo",
    "created_at": "2026-06-19T10:35:00.111111",
    "updated_at": "2026-06-19T10:35:00.111111"
  }
]
```

## Examples

### Complete Workflow

```bash
# Add some tasks
python task_cli.py add "Buy groceries"
python task_cli.py add "Prepare presentation"
python task_cli.py add "Call the dentist"

# View all tasks
python task_cli.py list

# Start working on the first task
python task_cli.py mark-in-progress 1

# Update a task description
python task_cli.py update 3 "Call the dentist tomorrow"

# Mark a task as done
python task_cli.py mark-done 1

# View only in-progress tasks
python task_cli.py list in-progress

# View only completed tasks
python task_cli.py list done

# Find a specific task
python task_cli.py find 2

# Delete a completed task
python task_cli.py delete 1

# View remaining tasks
python task_cli.py list
```

## Error Handling

The application includes robust error handling for common scenarios:

- **Invalid task ID**: "Error: Task with ID X not found."
- **Non-numeric ID**: "Error: Task ID must be a number."
- **Empty description**: "Error: Description cannot be empty."
- **Invalid status filter**: "Error: Unknown status filter 'X'."
- **File errors**: "Error: loading [error details]" or "Error: saving [error details]"

## Troubleshooting

### "python: command not found"

Make sure Python is installed and added to your PATH. Try using `python3` instead:

```bash
python3 task_cli.py list
```

### "tasks.json: Permission denied"

On Linux/macOS, ensure the directory is writable:

```bash
chmod 755 .
```

### Tasks are not saving

Ensure the directory has write permissions and there is enough disk space.

## Code Structure

The application consists of a single `task_cli.py` file containing:

- **TaskTracker class**: Handles all task management operations
  - `load_tasks()`: Load tasks from JSON file
  - `save_tasks()`: Save tasks to JSON file
  - `next_task_id()`: Generate the next available ID
  - `find_task_by_id()`: Locate a task by ID (internal method)
  - `add_task()`: Add a new task
  - `update_task()`: Update an existing task
  - `delete_task()`: Delete a task
  - `mark_task()`: Mark task with a status
  - `find_task()`: Find and display a specific task
  - `list_tasks()`: Display tasks with optional status filtering

- **main()**: Entry point that parses command-line arguments and executes commands

- **print_usage()**: Display help information

https://roadmap.sh/projects/task-tracker
