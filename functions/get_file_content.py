import os
from config import FILE_READ_LIMIT


def get_file_content(working_directory, file_path):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))

    valid_target_dir = os.path.commonpath([absolute_path, target_file]) == absolute_path
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file, "r") as f:
            content = f.read(FILE_READ_LIMIT)

            if f.read(1):
                content += f'\n[...File "{file_path}" truncated at {FILE_READ_LIMIT} characters]'
            return content

    except OSError as e:
        return f"Error: Cannot read file: {e}"
