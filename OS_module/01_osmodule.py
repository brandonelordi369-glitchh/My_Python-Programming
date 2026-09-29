import os

current_directory = os.getcwd()
print(current_directory)

ls_dir = os.listdir(current_directory)
print(ls_dir)

print()

if os.path.exists(path := (f"{os.getcwd()}/Python IDLEprograms/OS module in Python.py")):
    print(f"Yes. You did try on OS module earlier!\nHere is the path of your program;-\n{path}")
else:
    print("You're trying on OS module for the first time..")
