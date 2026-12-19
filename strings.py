subjects = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]

for subject in subjects:
    print(subject)


marks = []

for i in range(5):
    m = float(input("Enter marks: "))
    marks.append(m)

print("Total:", sum(marks))
print("Average:", sum(marks) / 5)
print("Highest:", max(marks))
print("Lowest:", min(marks))


student = {
    "name": "Rahul",
    "roll_number": 101,
    "marks": marks
}

print(student)


names = ["Rahul", "Aman", "Rohit", "Karan"]

search = input("Enter name to search: ")

if search.lower() in [name.lower() for name in names]:
    print("Name exists")
else:
    print("Name does not exist")


text = input("Enter a string: ")
frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print(frequency)