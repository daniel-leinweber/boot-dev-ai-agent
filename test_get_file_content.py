from functions.get_file_content import get_file_content


def print_file_content(working_directory: str, file_path: str):
    result = get_file_content(working_directory, file_path)
    if not result.startswith("Error:"):
        print(f"{file_path} length: {len(result)}")
        print(f"{file_path} truncated: {'truncated' in result}")
    print(result)


print_file_content("calculator", "lorem.txt")
print_file_content("calculator", "main.py")
print_file_content("calculator", "pkg/calculator.py")
print_file_content("calculator", "/bin/cat")
print_file_content("calculator", "pkg/does_not_exist.py")
