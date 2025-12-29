from functions.run_python_file import run_python_file

print("Results for 'main.py':")
print(run_python_file("calculator", "main.py"))
print()

print("Results for 'main.py with extra args':")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print()

print("Results for 'tests.py:")
print(run_python_file("calculator", "tests.py"))
print()

print("Results for '../main.py':")
print(run_python_file("calculator", "../main.py"))
print()

print("Results for 'nonexistent.py':")
print(run_python_file("calculator", "nonexistent.py"))
print()

print("Results for 'lorem.txt':")
print(run_python_file("calculator", "lorem.txt"))
print()
