def fibonacci(n):

    a = 0
    b = 1

    for i in range(n):

        print(a, end=" ")

        a, b = b, a + b


n = int(input("Enter the number of terms: "))

if n < 0:
    print("Enter a non-negative number")
else:
    fibonacci(n)
