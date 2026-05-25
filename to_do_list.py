import os

STATUSES = [
    'PENDING',
    'DONE'
]

def load_tasks(filename: str) -> list: 
    """
    Load tasks from a file and return them as a list of dictionaries.

    Each task is represented as a dictionary in the following format:
    [{'id': 1, 'status': 'PENDING', 'desc': 'Learn Python'}, ...]

    Args:
        filename (str): Path to the file containing task data.

    Returns:
        list[dict]: A list of task dictionaries. Returns an empty list
        if the file does not exist.
    """

    tasks = []

    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f: # קריאת הקובץ
            lines = f.readlines()
            for line in lines:
                mission_list = line.strip().split('|') # רשימה של חלקי המשימה
                
                if len(mission_list) == 3: # מיפוי חלקי המשימה
                    mission_dict = { 
                        'id': int(mission_list[0]),
                        'status': mission_list[1],
                        'desc': mission_list[2],
                    }
                    tasks.append(mission_dict)
    return tasks # רשימה של מילונים

def save_tasks(filename, tasks):
    """
    Save the task list to a file.

    Each task is written as a separate line in the following format:
    description|status|id
    """
    with open(filename, 'w', encoding='utf-8') as f:
        for task in tasks:
            f.write(f"{task['id']}|{task['status']}|{task['desc']}\n")

def add_task(filename, description):
    """
    Add a new task to the task file.

    The new task is created with:
    - ID: The next available ID number
    - status: set to 'PENDING'
    - desc: The provided description
    """
    tasks = load_tasks(filename) # שמירת מצב המשימות הנוכחי
    id = max([t['id'] for t in tasks], default=0) + 1 # בדיקה איזה איי די הבא בתור
    
    tasks.append({
        'id': id,
        'status': 'PENDING',
        'desc': description
    })

    save_tasks(filename, tasks) # כתיבת המשימות חזרה לקובץ


def find_task(tasks, task_id):
    """
    Finding task by ID if ID is exist
    """
    for task in tasks:
        if task['id'] == task_id:
            return task
            
    return None

def complete_task(filename, task_id):
    """
    Mark a task as completed.

    Changes the status of the task with the given ID
    from 'PENDING' to 'DONE'.

    If the task ID does not exist, an error message is displayed.
    """

    tasks = load_tasks(filename)
    task = find_task(tasks, task_id) # מחפש את המשימה הדרושה

    if not task:
        print("Task ID not found.")
        return
    
    print("Mission marked as Done!")
    task['status'] = 'DONE' # משנה את הסטטוס ל-בוצע
    save_tasks(filename, tasks)


def remove_task(filename, task_id):
    tasks = load_tasks(filename)

    task = find_task(tasks, task_id)
    tasks.remove(task) # מחיקת המשימה מתוך רשימת המשימות
    
    save_tasks(filename, tasks)


def list_tasks(filename):
    """
    Display all tasks in a formatted list.

    Tasks are shown in a readable format, for example:
    ☑ | 2 | Go to the gym
    ☐ | 3 | Finish the project
    """

    tasks = load_tasks(filename)
    if tasks:
        for task in tasks:
            check = '☐' if task['status'] == 'PENDING' else '☑'
            print(f"{check} | {task['id']} | {task['desc']}") # הדפסת המשימה בפורמט
    else:
        print("\nThere are no tasks!")

def list_tasks_by_status(filename, status):
    """
    Prints list of the mission with specific status
    """

    tasks = load_tasks(filename)
    if tasks:
        if status.upper() in STATUSES:
            print(f"====Status Tasks: {status}====")
            for task in tasks:
                if task['status'] == status:
                    print(f"{task['id']} | {task['desc']}")
        else:
            print("\nInvalid status.")
    else:
        print("\nThere are no tasks!")

def show_stat(filename):
    """
    Display task statistics.

    Counts the number of pending and completed tasks
    and prints a summary.

    Example output:
        Pending: 3
        Completed: 5
    """
    stat_data = {
        'PENDING': 0,
        'DONE': 0,
    }
    tasks = load_tasks(filename)
    for task in tasks:
        if task['status'] == 'PENDING':
            stat_data['PENDING'] += 1
        elif task['status'] == 'DONE':
            stat_data['DONE'] += 1
    
    print(f"""
        Pending: {stat_data['PENDING']},
        Completed: {stat_data['DONE']}
          """)

def input_validation(filename, input_type):
    while True:
        tasks = load_tasks(filename)
        if input_type.lower() == 'number':
            choice = input("Choose an option: ")
            if choice.isdigit():
                return choice
            
        elif input_type.lower() == 'status':
            task_status = input("Enter status type: ")
            if task_status.upper() in STATUSES:
                return task_status
            
        elif input_type.lower() == 'id':
            task_id = int(input("Task number: "))
            if find_task(tasks, task_id):
                return task_id
            
        print("Invalid choice. try again.")

def main():
    FILENAME = "tasks.txt"
    MENU = """
    \n=== To-Do List Manager ===
        1. Show Tasks
        2. Add Task
        3. Mark Task as Completed
        4. Remove Task
        5. Show Tasks by status
        6. Get Tasks Statistic
        7. Exit
"""
    while True:
        print(MENU)

        choice = input_validation(FILENAME, 'number')

        if choice == "1":
            list_tasks(FILENAME)

        elif choice == "2":
            desc = input("Task description: ")
            add_task(FILENAME, desc)
            print("Task added!")

        elif choice == "3":
            task_id = input_validation(FILENAME, 'id')
            complete_task(FILENAME, task_id)

        elif choice == "4":
            task_id = input_validation(FILENAME, 'id')
            remove_task(FILENAME, task_id)
        
        elif choice == "5":
            task_status = input_validation(FILENAME, 'status')
            list_tasks_by_status(FILENAME, task_status)
        
        elif choice == "6":
            show_stat(FILENAME)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()