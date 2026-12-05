import os

HISTORY_FILE = os.path.expanduser("~/.opsh_history")
history = []


def load_history():
    global history

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            history = file.read().splitlines()


def save_history():
    with open(HISTORY_FILE, "w") as file:
        for command in history:
            file.write(command + "\n")


def add_history(command):
    if command.strip():
        history.append(command)
        save_history()


def show_history():
    for i, command in enumerate(history, 1):
        print(f"{i}  {command}")


def get_history():
    return history
