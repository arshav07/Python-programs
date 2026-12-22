
def main():
    # For Loop Example
    print("Numbers from 1 to 5")
    for i in range(1, 6):
        print(i)

    # While Loop Example
    print("Numbers from 5 to 1")
    i = 5
    while i >= 1:
        print(i)
        i = i - 1

    # Even Numbers
    print("Even numbers from 1 to 10")
    for i in range(1, 11):
        if i % 2 == 0:
            print(i)


if __name__ == "__main__":
    main()
