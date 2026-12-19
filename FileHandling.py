

file = open("sample.txt", "w")
file.write("Hello, this is a sample text file")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()




name = input("Enter student name: ")
marks = input("Enter marks: ")

file = open("student.txt", "w")
file.write("Name: " + name + "\n")
file.write("Marks: " + marks)
file.close()

file = open("student.txt", "r")
print(file.read())
file.close()




try:
    num = int(input("Enter a number: "))
    print(num)
except ValueError:
    print("Invalid input")




try:
    file = open("student.txt", "r")
    data = file.read()

    if data == "":
        print("File is empty")
    else:
        print(data)

    file.close()

except FileNotFoundError:
    print("File does not exist")