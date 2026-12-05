import os
import shlex

CONFIG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    ".opshrc"
)


def load_config():
    config = {}

    if not os.path.exists(CONFIG_FILE):
        return config

    with open(CONFIG_FILE, "r") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if line.startswith("export "):
                line = line[7:].strip()

            if "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()

            try:
                parts = shlex.split(value.strip())
                value = parts[0] if parts else ""
            except ValueError:
                continue

            if key.isidentifier():
                config[key] = value

    return config
