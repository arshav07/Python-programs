
def write_to_file():
    """Write a message to sample.txt."""
    with open("sample.txt", "w", encoding="utf-8") as file:
        file.write("Hello! Welcome to Python file handling.")


def read_from_file():
    """Read and return the contents of sample.txt."""
    with open("sample.txt", "r", encoding="utf-8") as file:
        return file.read()


def append_to_file():
    """Append a new message to sample.txt."""
    with open("sample.txt", "a", encoding="utf-8") as file:
        file.write("\nLearning Python is interesting!")


def main():
    try:
        write_to_file()
        content = read_from_file()
        print("File contents:")
        print(content)

        append_to_file()
        print("\nNew content after appending:")
        print(read_from_file())

    except OSError as error:
        print("File operation failed:", error)


if __name__ == "__main__":
    main()
