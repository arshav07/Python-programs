
def main():
    numbers = [1, 2, 3, 4, 5]

    squares = list(map(lambda x: x * x, numbers))

    print("Original List:", numbers)
    print("Squared List:", squares)


if __name__ == "__main__":
    main()
