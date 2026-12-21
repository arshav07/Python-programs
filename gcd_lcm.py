a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x, y = a, b

while y != 0:
    x, y = y, x % y

gcd = x
lcm = abs(a * b) // gcd if gcd != 0 else 0

print("GCD:", gcd)
print("LCM:", lcm)
