from functions.get_file_content import get_file_content

lorem = get_file_content("calculator", "lorem.txt")

print("Results for 'lorem.txt':")
if lorem is not None:
    print(f"  {len(lorem)}")
    print(f'  {lorem.split("\n")[-1]}')
print()

print("Results for 'main.py':")
print(get_file_content("calculator", "main.py"))

print("Results for 'pkg/calculator.py':")
print(get_file_content("calculator", "pkg/calculator.py"))

print("Results for '/bin/cat':")
print(get_file_content("calculator", "/bin/cat"))
print()

print("Results for 'pkg/does_not_exist.py':")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
