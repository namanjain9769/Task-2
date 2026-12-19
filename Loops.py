for i in range(1, 101):
    print(i)


num = int(input("Enter number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


n = int(input("Enter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


word = input("Enter a word: ")
count = 0

for ch in word.lower():
    if ch in "aeiou":
        count += 1

print("Vowels:", count)


for num in range(2, 101):
    prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num)