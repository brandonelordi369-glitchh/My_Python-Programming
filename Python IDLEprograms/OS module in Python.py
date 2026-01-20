import os


"""* 📂 1. Working with directories (folders) *"""

print(os.getcwd())  # Get Current Working Directory

# os.chdir('/path/to/folder')  # Change Current Working Directory

print(os.listdir())  # Lists files and folders in current dir
# print(os.listdir('/home/user'))  # Specify path


# os.mkdir('new_folder')  # Create one folder
# os.makedirs('a/b/c')    # Create nested folders (like mkdir -p)

# os.rmdir('folder')        # Remove a folder (must be empty)
# os.removedirs('a/b/c')    # Remove nested folders if empty


"""* 📄 2. Working with files *"""

# os.remove('file.txt')  # Delete a file

# * Rename or move a file/folder * :-
# os.rename('old.txt', 'new.txt')
# os.rename('file.txt', '/new/path/file.txt')


"""* 📍 3. Path operations (cross-platform safe) *"""

# # Join parts into a path
# path = os.path.join('folder', 'file.txt')

# # Get absolute path
print(os.path.abspath('mytext.txt'))

# # Check if path/file/folder exists
print(os.path.exists('mytext.txt'))

# # Check if it's a file or directory
os.path.isfile('mytext.txt')
# os.path.isdir('Data_Sructures & Algorithms')  # Confusion ha ismein.



"""* 💻 4. Running system commands *"""

os.system('ls')           # Linux/macOS
# os.system('dir')          # Windows

os.system('echo Hello!')








'''ChatGPT karlo. Original documentation padhlo Python ki.'''
# byee!
