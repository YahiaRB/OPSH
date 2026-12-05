import os
import re

# Shell variables
variables = dict(os.environ)

# Last command status and background process PID
last_status = 0
last_background_pid = ""


def set_variable(name, value):
    if not name.isidentifier():
        raise ValueError("Invalid variable name")
    variables[name] = str(value)


def get_variable(name):
    return variables.get(name, os.environ.get(name, ""))


def export_variable(name, value):
    set_variable(name, value)
    os.environ[name] = str(value)


def set_last_status(status):
    global last_status
    last_status = int(status)


def set_last_background_pid(pid):
    global last_background_pid
    last_background_pid = str(pid)


def expand_variables(command):
    pattern = r'\$\{([A-Za-z_][A-Za-z0-9_]*)\}|\$([A-Za-z_][A-Za-z0-9_]*)|\$\?|\$!'

    def replace(match):
        token = match.group(0)

        if token == "$?":
            return str(last_status)

        if token == "$!":
            return last_background_pid

        name = match.group(1) or match.group(2)
        return get_variable(name)

    return re.sub(pattern, replace, command)


if __name__ == "__main__":
    set_variable("NAME", "Yahia")

    print(expand_variables("Hello $NAME"))
    print(expand_variables("Hello ${NAME}"))

    export_variable("CITY", "Sale")
    print("City:", get_variable("CITY"))

    set_last_status(0)
    print("Last status:", expand_variables("$?"))

    set_last_background_pid(1234)
    print("Last background PID:", expand_variables("$!"))
