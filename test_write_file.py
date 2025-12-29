from functions.write_file import write_file

print("Results for 'lorem.txt':")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print()

print("Results for 'morelorem.txt':")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print()

print("Results for 'temp.txt':")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
print()
