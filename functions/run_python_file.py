import os
import subprocess
from config import PROCESS_TIMEOUT


def run_python_file(working_directory, file_path, args=None):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))

    valid_target_file = (
        os.path.commonpath([absolute_path, target_file]) == absolute_path
    )
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    elif not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]
    command.extend(args or [])

    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=PROCESS_TIMEOUT
        )
        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        if result.stdout:
            output.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output.append(f"STDERR: {result.stderr}")

        if not result.stdout and not result.stderr:
            output.append("No output produced")

        return "\n".join(output)

    except OSError as e:
        return f"Error: executing Python file: {e}"
    except subprocess.TimeoutExpired:
        return (
            f"Error: executing Python file: timed out after {PROCESS_TIMEOUT} seconds"
        )
