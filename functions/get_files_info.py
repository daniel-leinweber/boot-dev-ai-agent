import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_directory = os.path.normpath(
            os.path.join(absolute_working_directory, directory)
        )

        is_valid_target_dir = (
            os.path.commonpath([absolute_working_directory, target_directory])
            == absolute_working_directory
        )

        if not is_valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'

        # return f'Success: "{directory}" is within the working directory'

        # Iterate over the items in the target_directory
        # For each item get:
        # - name
        # - file size
        # - isdir

        items: list[str] = []
        for item in os.listdir(target_directory):
            item_path = os.path.join(target_directory, item)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)
            items.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(items)

    except Exception as ex:
        return f'Error: "{directory}" could not be parsed! Exception: {ex}'
