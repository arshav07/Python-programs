# Writing to a file

with open("sample.txt", "w") as file:
    file.write("Hello! Welcome to Python file handling.")

# Reading from a file

with open("sample.txt", "r") as file:
    content = file.read()

print(content)

# Appending to a file

with open("sample.txt", "a") as file:
    file.write("\nLearning Python is interesting!")
