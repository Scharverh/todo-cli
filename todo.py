# %%

import json
import sys
import os
import tempfile

TASK_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "TODO_LIST.txt"
)

def validate_tasks(tasks):
    if not isinstance(tasks, list):
        raise ValueError("Task data must be a list.")

    required_keys = {"taskID", "description", "status"}
    task_ids = set()

    for index, task in enumerate(tasks):

        if not isinstance(task, dict):
            raise ValueError(f"Task at position {index} is not a dictionary.")

        if not required_keys.issubset(task.keys()):
            raise ValueError(f"Task at position {index} is missing required keys.")

        if type(task["taskID"]) != int or task["taskID"] <= 0:
            raise ValueError(f"Task at position {index} has an invalid ID.")

        if not isinstance(task["description"], str) or not task["description"].strip():
            raise ValueError(f"Task at position {index} has an invalid description.")

        if task["status"] not in ("PENDING", "DONE"):
            raise ValueError(f"Task at position {index} has an invalid status.")

        if task["taskID"] in task_ids:
            raise ValueError(f"Duplicate task ID: {task['taskID']}")

        task_ids.add(task["taskID"])

def load_tasks():
    with open(TASK_FILE, "r") as file:
        tasks = json.load(file)

    validate_tasks(tasks)
    return tasks

def save_tasks(task_list):
    temp_path = None

    try:
        target_path = TASK_FILE
        target_dir = os.path.dirname(target_path)

        with tempfile.NamedTemporaryFile(
            mode="w",
            dir=target_dir,
            delete=False
        ) as temp_tasks:
            temp_path = temp_tasks.name
            json.dump(task_list, temp_tasks)
            temp_tasks.flush()
            os.fsync(temp_tasks.fileno())

        os.replace(temp_path, target_path)
        temp_path = None

        return True

    except (OSError, TypeError) as error:
        print(f"Could not save tasks: {error}")
        return False

    finally:
        if temp_path is not None:
            try:
                os.remove(temp_path)

            except FileNotFoundError:
                pass

            except OSError as error:
                print(f"Warning: Could not remove temporary file: {error}")

try:
    tasks = load_tasks()

except json.JSONDecodeError:
    print("File is corrupted. Unable to load.")
    sys.exit()

except ValueError as error:
    print(f"Invalid task data: {error}")
    sys.exit()

except FileNotFoundError:
    tasks = []
    if not save_tasks(tasks):
        print("Could not create the to-do list file.")
        sys.exit()
    
    

print("Welcome to my to-do list app")

taskID = max((task["taskID"] for task in tasks), default=0)

while True:
    print("\n========== TO-DO LIST ==========")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    try:
        selection = int(input("Select an option: "))
    except ValueError:
        print("Error: Please enter a number from 1 to 5.")
        continue

    if selection == 1:
        description = input("Enter the task description: ").strip()

        if not description:
            print("Error: Task description cannot be empty.")
        else:
            taskID += 1

            new_task = {
                "taskID": taskID,
                "description": description,
                "status": "PENDING"
            }
            
            tasks.append(new_task)

            if save_tasks(tasks):
                print("Task added successfully.")
            else:
                tasks.remove(new_task)
                taskID = max((item["taskID"] for item in tasks), default=0)
                print("Error: Task could not be saved. Changes reverted.")

    elif selection == 2:
        print("You selected: View tasks")
        if not tasks:
            print("No tasks available.")
        else:
            for task in tasks:
                print(f'{task["taskID"]}. {task["description"]} - {task["status"]}')

    elif selection == 3:
        try:
            task_id = int(input("Enter the task ID to complete: "))
        except ValueError:
            print("Error: Please enter a valid task ID.")
            continue

        task = next((item for item in tasks if item["taskID"] == task_id), None)
        if task is None:
            print("Error: Task not found.")

        elif task["status"] == "DONE":
            print("Task is already completed.")

        else:
            previous_status = task["status"]
            task["status"] = "DONE"

            if save_tasks(tasks):
                print("Task marked as DONE and saved.")
            else:
                print("Operation failed. Task was not saved.")
                task["status"] = previous_status

    elif selection == 4:
        try:
            task_id = int(input("Enter the task ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid task ID.")
            continue

        task = next((item for item in tasks if item["taskID"] == task_id), None)

        if task is None:
            print("Error: Task not found.")
        else:
            locate_del = tasks.index(task)

            tasks.remove(task)

            if save_tasks(tasks):
                print("Task deleted successfully.")
            else:
                tasks.insert(locate_del, task)
                print("Saving failed. Task deletion has been reversed.")

    elif selection == 5:
        print("Thank you for choosing TO-DO LIST by Scharverh Goodbye!")
        break

    else:
        print("Error: Invalid selection. Please choose 1 through 5.")


# %%
