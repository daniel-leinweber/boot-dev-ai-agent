import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        absolute_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        is_valid_target_dir = (
            os.path.commonpath([absolute_working_directory, absolute_file_path])
            == absolute_working_directory
        )

        if not is_valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absolute_file_path]

        for arg in args or []:
            command.extend(arg)

        result = subprocess.run(
            command,
            cwd=absolute_working_directory,
            check=True,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output: str = ""
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}\n"
        if not result.stdout and not result.stderr:
            output += "No output produced\n"
        if result.stdout:
            output += f"STDOUT:{result.stdout}\n"
        if result.stderr:
            output += f"STDERR:{result.stderr}\n"

        return output
    except Exception as ex:
        return f"Error: executing Python file: {ex}"
