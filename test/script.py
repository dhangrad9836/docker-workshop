# import the pathlib from Path to work with filesystem directories
from pathlib import Path

# store the current working directory where the folder of script.py is being run into current_dir
current_dir = Path.cwd()
# this takes the current file which is this file scripty.py and store into current_file as an object
current_file = Path(__file__).name

# this will print out the current directory
print(f"Files in {current_dir}:")

# this will iterate throught he current directory files
for filepath in current_dir.iterdir():
    # filepath.name gives the filename of the current item..if it matches the script's own filename then continue or (skip it)
    # preventing the script from listing itself
    if filepath.name == current_file:
        continue
    # print the name of each file/folder in the directory   
    print(f"  - {filepath.name}")

    # if it's a file and not a folder, open it, read it and print it
    if filepath.is_file():
        content = filepath.read_text(encoding='utf-8')
        print(f"    Content: {content}")