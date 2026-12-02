File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","w")
File.write("Hello b virak \nhello lecturer ")
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","r")
print(File.read())
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","a")
File.write("\nhello junior")
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","r")
print(File.read())
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","a")
File.write("\nAnn")
File.write("\nBob")
File.write("\nVivath")
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","r")
print(File.read())
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","r",encoding="utf-8")
print(File.read().upper())
File.close()

File = open("C:/Users/User/OneDrive/Documents/python/exercise txt test.txt","r",encoding="utf-8")
line = len(File.read().splitlines())
print(line)
File.close()

import pathlib as path 
path.Path("pathbackup").mkdir(exist_ok=True)