import os


def get_files_info(working_directory, directory="."):
    out, is_valid_path = _get_valid_path(working_directory, directory)
    if is_valid_path == False:
        return out

    list_string = []
    for name in os.listdir(out):
        item_path = os.path.join(out, name)
        file_size = os.path.getsize(item_path)
        is_dir = os.path.isdir(item_path)
        list_string.append(f"- {name}: file_size={file_size} bytes, is_dir={is_dir}")

    return "\n".join(list_string)


def _get_valid_path(working_directory, directory):
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, directory))

    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
    if not valid_target_dir:
        return (
            f'Error: Cannot list "{directory}" as it is outside the permitted working directory',
            False,
        )

    if not os.path.isdir(target_dir):
        return (f'Error: "{directory}" is not a directory', False)

    return (target_dir, True)
