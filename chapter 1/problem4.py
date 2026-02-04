import os

# Path of the directory
path = "C:\\Users\\A\\Desktop\\python\\chapter 1"

# List all files and folders in the directory
files = os.listdir(path)

# Print the contents
for item in files:
    print(item)
