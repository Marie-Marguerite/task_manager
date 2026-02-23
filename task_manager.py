# ===== Importing external modules ===========
from datetime import date, datetime
from tabulate import tabulate
import os

BASE_DIR = os.path.dirname(__file__)
USERS_FILE = os.path.join(BASE_DIR, "user.txt")
TASKS_FILE = os.path.join(BASE_DIR, "tasks.txt")


# ==== HELPERS ====
# Take today's date
def today_str() -> str:
    return date.today().isoformat()  # "2026-02-21"


# Read users
def read_all_users() -> dict[str, str]:
    '''
    if file is missing
        create it
    Read the user from user.txt file,
        if line is empty - skip it and continue
        if line has data - split it/extract values - add to users dict
    if no users
        created default admin user
    if FileNotFound
        create file
        create default admin user

    return: disc with users (ie users)
    '''
    users = {}
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()  # remove "\n"

                # if no content in that line
                if not line:
                    continue

                # extract values
                username, password = line.split(", ")

                # add to dictionary
                users[username] = password

        if not users:
            # Create default admin user
            with open(USERS_FILE, "w", encoding="utf-8") as file:
                file.write("admin, adm1n\n")
            users["admin"] = "adm1n"
            print("Default admin user created (admin - adm1n).")

    except FileNotFoundError:
        # Create default admin user
        with open(USERS_FILE, "w", encoding="utf-8") as file:
            file.write("admin, adm1n\n")
        users["admin"] = "adm1n"
        print("Default admin user created (admin - adm1n).")

    return users


# Write users
def save_users(users) -> None:
    '''
    write users to users.txt

    :param user_name:
    :param password:
    Retrun: None
    '''
    try:
        with open(USERS_FILE, "w", encoding="utf-8") as file:
            for username, password in users.items():
                file.write(f"{username}, {password}\n")
    except Exception as e:
        print(f"Save users error: {e}")


# Read tasks
def read_all_tasks():
    '''
    Read the task from task.txt file,
    create Tasks and
    add to tasks
    Return: dic with tasks
    '''
    tasks = []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()  # clean
                # if no data in line
                if not line:
                    continue
                # split out data
                data = line.split(", ")

                # if line data is wrong
                if len(data) != 6:
                    continue

                # extract values
                username, title, description, assigned_date, due_date, completed = data

                # create Task object
                task = Task(username, title, description, assigned_date, due_date, completed)
                # add to tasks lists
                tasks.append(task)
    except FileNotFoundError:
        print("Task file not found")

    return tasks


# Append tasks to .txt and list
def save_task(task, tasks) -> None:
    '''
    append new task to tasks list & tasks.txt

    Retrun: None
    '''
    try:
        with open(TASKS_FILE, "a", encoding="utf-8") as file:
            line = (
                f"{task.username}, "
                f"{task.title}, "
                f"{task.description}, "
                f"{task.assigned_date}, "
                f"{task.due_date}, "
                f"{task.completed}\n"
            )
            # append string format of Task obj to tasks.txt
            file.write(line)
            # add Task obj to tasks list
            tasks.append(task)
    except Exception as e:
        print(f"Save tasks error: {e}")


# Save all tasks
def save_all_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            for task in tasks:
                line = (
                    f"{task.username}, "
                    f"{task.title}, "
                    f"{task.description}, "
                    f"{task.assigned_date}, "
                    f"{task.due_date}, "
                    f"{task.completed}\n"
                )
                file.write(line)
    except Exception as e:
        print(f"Error: {e}")


# Card display task
def card_display_task(task, display_nr) -> None:
    print("-" * 40)
    if display_nr is not None:
        print(f"Task #{display_nr}")
        print("-")

    print(
        f"{'Title:':18}{task.title}\n"
        f"{'Assigned to:':18}{task.username}\n"
        f"{'Assigned date:':18}{task.assigned_date}\n"
        f"{'Due date:':18}{task.due_date}\n"
        f"{'Completed:':18}{task.completed}\n"
        f"Description:\n{task.description}\n"
        f"{'-' * 40}\n"
    )


# ==== CLASSES ====
# Tasks
class Task:
    def __init__(self, username, title, description, assigned_date, due_date, completed):
        self.username = username
        self.title = title
        self.description = description
        self.assigned_date = assigned_date
        self.due_date = due_date
        self.completed = completed

    # Methods
    # Mark as complete
    def mark_as_complete(self):
        self.completed = "Yes"

    # Change username (asign to different person)
    def change_username(self, change_username_to):
        self.username = change_username_to

    # Change due date



# ==== FUNCTIONS ====
# login(users)
def login(users) -> str:
    '''
    while loop
    get username & password
    validate against registered users
    return: current_user
    '''
    print("\nLOGIN\n")
    while True:
        # get username
        username = input("Username: ").strip()
        # is username is registered
        if username and username in users:
            # get password
            while True:
                password = input("Password: ")
                # if not blank and password match with username
                if password and users[username] == password:
                    return username
                else:
                    print(f"Please enter a valid password for {username}. ")
                    continue
        else:
            print("Please enter a registered username: ")
            continue


# register_user(users)
def register_user(users: dict[str, str]) -> None:
    '''
    Add a new user to the registered users (user.txt)
    - get user input for:
        new username
        new password
        password confirmation
    - Check if username already exists
    - Check if the new password and confirmed password are the same
    - If same:
        create User
        save
    - else: present a relevant error message

    return: print success/error
    '''
    # Block non-admin users from registering other users
    if current_user != 'admin':
        print("\nSorry, only the admin user can register other users. \n")
        return

    print("\nREGISTER A NEW USER\n")

    while True:
        username = input("Username: ").strip()
        if not username:
            print("please enter a username. ")
            continue

        if username in users:
            print(f"The username {username} already exists. Please enter a unique username. ")
            continue

        # get password input
        while True:
            password = input("Password (min of 5 characters): ").strip()

            # if too short
            if len(password) < 5:
                print("Please enter a password with a minimum of 5 characters. ")
                continue

            # confirm password
            confirm_password = input("Confirm password: ").strip()

            # if password mismatch
            if password != confirm_password:
                print("Passwords do not match. ")
                continue

            break

        users[username] = password
        save_users(users)
        print(f"User registered: {username}")
        return


# add_task(tasks)
def add_task(tasks: list[Task], users: dict[str, str]) -> None:
    '''
    Add a new task to tasks (task.txt)
    - get user input for (continiously validating all):
        the username of the person whom the task is assigned to,
        the title of the task,
        the description of the task, and
        the due date of the task.
    - Then, take:
        the current date
        "No" for completion
    - create Task
    - save

    return: disp success/error
    '''
    print("\nADD NEW TASK\n")

# completed
    completed = "No"

    # GET USER INPUT
    # username
    while True:
        username_input = input("Username: ").strip()
        if username_input and username_input in users:
            username = username_input
            break
        else:
            print("Please enter a registered username. ")

    # title
    while True:
        title_input = input("Task title: ").strip().lower()
        if title_input:
            title = title_input.title()
            break
        else:
            print("Please enter a title for the task. ")

    # description
    while True:
        description_input = input("Task description (max 150 characters): ").strip().lower()
        if description_input:
            if len(description_input) <= 150:
                description = description_input.capitalize()
                break
            else:
                print("Discription is too long (max 150 characters). ")
                continue
        else:
            print("Please enter a task description. ")

    # assigned date
    assigned_date_str = today_str()
    assigned_date_date = date.fromisoformat(assigned_date_str)

    # due date
    while True:
        # get user input
        due_date_input = input("Due date (YYYY-MM-DD): ").strip()

        # if incorrect date format
        try:
            due_date_date = datetime.strptime(due_date_input, "%Y-%m-%d").date()
        except ValueError:
            print("Please use the date format YYYY-MM-DD (eg. 2026-02-22). ")
            continue

        # if due date is before assigned_date
        if due_date_date < assigned_date_date:
            print("Due date cannot be before assigned date (today). ")
            continue

        due_date = due_date_input  # str
        break

    # CREATE TASK AND APPEND
    task = Task(username, title, description, assigned_date_str, due_date, completed)
    save_task(task, tasks)
    print(f"Task created: {task.title}")


# view_all_tasks(tasks)
def view_all_tasks(tasks) -> None:
    '''
    need tasks:
        display tasks as card
    return: prints tasks card style
    '''
    print("\nALL TASKS\n")
    if not tasks:
        print("There are currently no tasks.")
    else:
        for index, task in enumerate(tasks):
            card_display_task(task, index + 1)


# view_my_tasks(tasks, current_user)
def view_my_tasks(tasks: list[Task], current_user: str) -> None:
    # todo continue here
    # todo add part 2 requirements for (c)omplete, (e)dit
    # todo possibly make this function more modular, thus other functions are ? in this function as it too has a menu
    # todo https://chatgpt.com/g/g-p-69787d7416408191a1ef4dd042a73705-datascience-tasks/c/6999b44f-fb98-832f-904b-d1e7e52945a6
    '''
    need current_user & tasks
    for each index, task in tasks
        if username is the same as current user
            (keeping count)
            add to row
            add counter, index tuple to lookup dict
    tabulate matched tasks (summary version)

    get input for which task to view in detail
    match task number (from summary table) to index in tasks (using lookup dict)
    display details of selected task

    return: disp tabulate matched tasks/error
    '''
    print("\nMY TASKS\n")

    # If no tasks
    if not tasks:
        print("There are currently no tasks. ")
        return

    # Prep to display summary of all my tasks
    my_tasks_lookup = {}  # dict[int, int] (shown_number, index in tasks lists)
    rows = []
    counter = 0

    # build rows
    for index, task in enumerate(tasks):
        if task.username == current_user:
            # Increase counter for my tasks
            counter += 1
            # create row
            rows.append([counter, task.title, task.due_date, task.completed])
            # add to counter-index lookup dict
            my_tasks_lookup[counter] = index

    # if no my_tasks
    if counter == 0:
        print("You have no tasks assigned to you. ")
        return

    while True: # !
        # Prep to display summary of all my tasks
        my_tasks_lookup = {}  # dict[int, int] (shown_number, index in tasks lists)
        rows = []
        counter = 0

        # build rows
        for index, task in enumerate(tasks):
            if task.username == current_user:
                # Increase counter for my tasks
                counter += 1
                # create row
                rows.append([counter, task.title, task.due_date, task.completed])
                # add to counter-index lookup dict
                my_tasks_lookup[counter] = index

            # Display table of tasks (summary)
            print(tabulate(rows, headers=["Nr", "Title", "Due Date", "Done"], tablefmt="simple"))

        # todo change this menu: (m)ain menu, (d)etails of a task, (cu) chainge username, (cd) change due date
        mtm_selection = input(
            "\nMY TASKS MENU\n"
            "d - view task details\n"
            "c - complete a task"
            "ed - edit due date\n"
            "rt - reassign task\n"
            "m - main menu\n"
            ": "
        ).strip().lower()


        # Display details menu
        selection = input(
            "\nMY TASKS MENU\n"
            f"- enter a task number (1-{counter}) for task details\n"
            "- 'm' for main menu\n"
            ": "
        ).strip().lower()

        # if no input
        if not selection:
            print("Please make a selection. ")
            continue

        # if m - main menu
        if selection == "m":
            return  # return to main menu

        # if task number - dispaly task details
        try:
            selection_nr = int(selection)
        except ValueError:
            print("Please enter either a number or 'm'. ")

        if 1 <= selection_nr <= counter:
            # lookup selected_counter for task index in tasks
            task_index = my_tasks_lookup[selection_nr]
            # display task as card
            card_display_task(tasks[task_index], selection_nr)
        else:
            print("That number is not on the list. ")


def view_completed_tasks(tasks: list[Task], current_user) -> None:
    '''
    check if any task is completed == Yes
    diplay in card format
    '''
    if current_user != "admin":
        print("Sorry, only admin can view completed tasks. ")
        return

    # if no tasks
    if not tasks:
        print("There are currently no tasks. ")
        return

    completed_tasks = [task for task in tasks if task.completed == "Yes" ]

    if not completed_tasks:
        print("There are no completed tasks yet. ")
        return

    for index, task in enumerate(completed_tasks):
        card_display_task(task, index + 1)


def del_task(tasks: list[Task], current_user: str) -> None:
    # block non-admin users
    if current_user != "admin":
        print("Sorry, only admin can delete tasks. ")
        return

    # no tasks
    if not tasks:
        print("There are currently no tasks to delete. ")
        return

    # Display summary of all tasks
    rows = []
    # Build rows
    for index, task in enumerate(tasks):
        # create row
        rows.append([index + 1, task.username, task.title, task.due_date, task.completed])
    # Display table of tasks (summary)
    print(tabulate(rows, headers=["Nr", "Assigned to", "Title", "Due Date", "Done"], tablefmt="grid"))

    while True:
        # Display details menu
        selection = input(
            "\nDeletion Menu\n"
            f"- enter a task number (1-{len(tasks)}) to delete it\n"
            "- 'm' for main menu\n"
            ": "
        ).strip().lower()

        # if no input
        if not selection:
            print("Please make a selection. ")
            continue

        # if m - main menu
        if selection == "m":
            return  # return to main menu

        # if task number - dispaly task details
        try:
            selection_nr = int(selection)
        except ValueError:
            print("Please enter either a number or 'm'. ")

        if 1 <= selection_nr <= len(tasks):
            deleted = tasks.pop(selection_nr - 1)
            save_all_tasks(tasks)
            print(f"Task deleted: {deleted.title}")
            return
        else:
            print("That number is not on the list. ")


# ==== LISTS + VARIABLES + PREP ====
users = read_all_users()  # dict
tasks = read_all_tasks()  # list
current_user = ""


# ==== PROGRAM: LOGIN ====
current_user = login(users)

# ==== PROGRAM: MENU ====
while True:
    # Present the menu to the user and
    # make sure that the user input is converted to lower case.
    if current_user == "admin":
        menu_choice = input(
            "\nMAIN MENU\n"
            "\nSelect one of the following options:\n"
            "r - register a user\n"
            "a - add task\n"
            "va - view all tasks\n"
            "vm - view my tasks\n"
            "vc - view completed tasks\n"
            "del - delete tasks\n"
            "e - exit\n"
            ).strip().lower()

    else:
        menu_choice = input(
            "\nMAIN MENU\n"
            "\nSelect one of the following options:\n"
            "a - add task\n"
            "va - view all tasks\n"
            "vm - view my tasks\n"
            "e - exit\n"
        ).strip().lower()

    # menu items only available to admin
    if menu_choice == 'r':
        register_user(users)

    elif menu_choice == 'a':
        add_task(tasks, users)

    elif menu_choice == 'va':
        view_all_tasks(tasks)

    elif menu_choice == 'vm':
        view_my_tasks(tasks, current_user)

    elif menu_choice == "vc":
        view_completed_tasks(tasks, current_user)

    elif menu_choice == "del":
        del_task(tasks, current_user)

    elif menu_choice == 'e':
        print('Goodbye!!!')
        exit()

    else:
        print("Please choose an option from the menu. ")
