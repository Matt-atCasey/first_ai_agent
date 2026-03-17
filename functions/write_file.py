import os


def write_file(working_directory, file_path, content):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))

    valid_target_dir = os.path.commonpath([absolute_path, target_file]) == absolute_path
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    parent_dir = os.path.dirname(target_file)
    os.makedirs(parent_dir, exist_ok=True)

    try:
        with open(target_file, "w") as f:
            content = content
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except OSError as e:
        return f"Error: Cannot write to file: {e}"
