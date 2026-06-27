
import os

print("========================")
print("study notes organizer")
print("========================")


# Read file

with open("science_notes.txt","r")as f:
    for line in f:
        print(line.strip())
print()

# Count words using split method
with open("maths_notes.txt","r")as f:
    for line in f:
        words = line.split()
        print(len(words),"->",line.strip())
print()

#Merge file

if os.path.exists("all_notes.txt"):
    print("all_notes.txt exists.")
else:
    print("all_notes.txt doesn't exists.")

# Merge files into one file
content = ""
with open("science_notes.txt","r")as f:
    content += "------Science_notes.txt---------\n"
    content += f.read() + "\n"

with open("maths_notes.txt","r")as f:
    content += "------Maths_notes.txt---------\n"
    content += f.read() + "\n"

with open("all_notes.txt","w")as out:
    out.write(content)

print("Saved to all_notes.txt")
print()


# Remove file
if os.path.exists("all_notes.txt"):
    os.remove("all_notes.txt")
    print("all_notes.txt removed")
else:
    print("all_notes.txt doesn't found.")
print()
