"""
Start a service with the port of a settings file.
A lock file prevents a second start at the same time.
"""

import json
import pathlib

LOCK_FILE = pathlib.Path("service.lock")  # it is there only while the service starts
MINIMUM_PORT = 1024  # the ports below belong to the system
MAXIMUM_PORT = 65535  # there are no ports above
LOCK_MESSAGE = "The service is starting already."  # answer to a second start

# answer to settings without a number for the port, also to a damaged file
PORT_MESSAGE = "The settings need a port that is a whole number."


class PortError(Exception):
    """
    Error for a port that the service must not use.
    """


def _load_port(path: pathlib.Path) -> int:
    """
    Load the port from a settings file.
    """
    with open(path, encoding="utf-8") as file:
        settings = json.load(file)

    # port must be a whole number between the limits
    port = int(settings["port"])
    if port < MINIMUM_PORT or port > MAXIMUM_PORT:
        warning_message = f"port {port} is not between {MINIMUM_PORT} and {MAXIMUM_PORT}"
        raise PortError(warning_message)

    # expose the port
    return port


def _remove_lock(path: pathlib.Path) -> None:
    """
    Remove the lock file, also when it is gone already.
    """
    try:
        path.unlink()
    except FileNotFoundError:
        # ignore the error, there is nothing left to remove
        pass


def start_service(settings_path: pathlib.Path, lock_path: pathlib.Path) -> str:
    """
    Start the service and get the message for the user.
    """
    if lock_path.exists():
        return LOCK_MESSAGE

    # create the lock file, it stops a second start
    lock_path.write_text("starting\n", encoding="utf-8")

    # load the port, else runs only without an error and finally always
    try:
        port = _load_port(settings_path)
    except (KeyError, ValueError):
        message = PORT_MESSAGE
    except PortError as error:
        message = f"Not started: {error}."
    else:
        message = f"The service starts on port {port}."
    finally:
        _remove_lock(lock_path)

    # expose the message
    return message


def main() -> None:
    """
    Ask for the settings file and start the service.
    """
    name = input("Settings file: ")

    # start the service, a missing or protected file is a kind of OSError
    try:
        print(start_service(settings_path=pathlib.Path(name), lock_path=LOCK_FILE))
    except OSError as error:
        print(f"Not started: {error}")


if __name__ == "__main__":
    main()
