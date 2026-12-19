def largest(a, b, c):
    return max(a, b, c)

print(largest(10, 20, 30))


def prime(num):
    if num < 2:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True

n = int(input("Enter number: "))

if prime(n):
    print("Prime")
else:
    print("Not Prime")


def average(marks):
    return sum(marks) / len(marks)

marks = [80, 90, 75, 85, 95]

print("Average:", average(marks))


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

a = float(input("Enter first number: "))
op = input("Enter operator: ")
b = float(input("Enter second number: "))

if op == "+":
    print(add(a, b))
elif op == "-":
    print(subtract(a, b))
elif op == "*":
    print(multiply(a, b))
elif op == "/":
    print(divide(a, b))
else:
    print("Invalid operator")