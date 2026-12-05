import os
import sys
import shlex
import subprocess

import variables
import history
import completion
import config


def load_shell_config():
    """Load shell configuration."""
    settings = config.load_config()

    for name, value in settings.items():
        variables.export_variable(name, value)


def execute_command(command):
    """Execute built-in and external commands."""

    command = variables.expand_variables(command.strip())

    if not command:
        return True

    try:
        args = shlex.split(command)
    except ValueError as error:
        print(f"OPSH: {error}")
        variables.set_last_status(2)
        return True

    if not args:
        return True

    background = args[-1] == "&"

    if background:
        args.pop()

    if not args:
        return True

    cmd = args[0]

    if cmd == "exit":
        status = int(args[1]) if len(args) > 1 else variables.last_status
        history.save_history()
        sys.exit(status)

    elif cmd == "cd":
        path = args[1] if len(args) > 1 else os.path.expanduser("~")

        try:
            os.chdir(path)
            variables.set_last_status(0)
        except OSError as error:
            print(f"cd: {error}")
            variables.set_last_status(1)

    elif cmd == "pwd":
        print(os.getcwd())
        variables.set_last_status(0)

    elif cmd == "history":
        history.show_history()
        variables.set_last_status(0)

    elif cmd == "export":
        if len(args) == 1:
            for name, value in sorted(os.environ.items()):
                print(f"declare -x {name}={shlex.quote(value)}")
        else:
            success = True

            for item in args[1:]:
                if "=" in item:
                    name, value = item.split("=", 1)
                else:
                    name = item
                    value = variables.get_variable(name)

                try:
                    variables.export_variable(name, value)
                except ValueError:
                    print(f"export: invalid variable name: {name}")
                    success = False

            variables.set_last_status(0 if success else 1)

    elif cmd == "clear":
        os.system("clear")
        variables.set_last_status(0)

    else:
        try:
            if background:
                process = subprocess.Popen(args, env=os.environ.copy())
                variables.set_last_background_pid(process.pid)
                print(f"[{process.pid}]")
                variables.set_last_status(0)
            else:
                result = subprocess.run(args, env=os.environ.copy())
                variables.set_last_status(result.returncode)

        except FileNotFoundError:
            print(f"OPSH: command not found: {cmd}")
            variables.set_last_status(127)

        except OSError as error:
            print(f"OPSH: {error}")
            variables.set_last_status(126)

    return True


def main():
    print("=" * 40)
    print("       WELCOME TO OPSH SHELL")
    print("       Operating System Project")
    print("       ROLE 3")
    print("=" * 40)

    load_shell_config()
    history.load_history()
    completion.setup_completion()

    while True:
        try:
            prompt = f"OPSH:{os.getcwd()}$ "
            command = input(prompt)

            if not command.strip():
                continue

            history.add_history(command)
            execute_command(command)

        except KeyboardInterrupt:
            print("\nUse 'exit' to leave OPSH.")

        except EOFError:
            print("\nExiting OPSH...")
            history.save_history()
            break


if __name__ == "__main__":
    main()
