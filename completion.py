import os
import readline
import glob

COMMANDS = [
    "cd", "ls", "pwd", "mkdir",
    "rmdir", "touch", "cat", "echo",
    "clear", "history", "exit"
]


def complete(text, state):
    options = []

    # Complete commands
    options.extend(
        command for command in COMMANDS
        if command.startswith(text)
    )

    # Complete files and directories
    options.extend(glob.glob(text + "*"))

    options = sorted(set(options))

    if state < len(options):
        return options[state]

    return None


def setup_completion():
    readline.set_completer(complete)
    readline.parse_and_bind("tab: complete")
