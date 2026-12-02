try:
    with open("once.txt","x",encoding="utf-8") as file:
        file.write("hello world")
    print("once.txt create !")
except FileExistsError:
    print("once.txt already exists-nothing was overwritten ")

import os 
print("Your file is located at :")
print(os.path.abspath("once.txt"))

from pathlib import Path

locate = Path("C:/Users/User/OneDrive/Documents/python")
locate.mkdir(exist_ok=True)

source = Path("once.txt")
destination = locate / "copy.txt"

destination.write_bytes(source.read_bytes())