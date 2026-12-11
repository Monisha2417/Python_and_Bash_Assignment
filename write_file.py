# Task 3: Write to a File
# Creates a text file and writes some content to it.

file = open("notes.txt", "w")
file.write("Hello, this is my Python assignment.\n")
file.write("I am learning file handling in Python.\n")
file.write("Writing to a file is done using open() and write().\n")
file.close()

print("notes.txt created and content written successfully.")
