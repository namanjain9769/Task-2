a=1
b=2.5
c="Sandeep Saini"
d=True

print(type(a))
print(type(b))
print(type(c))
print(type(d))    


celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit:", fahrenheit)


length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area:", length * width)
print("Perimeter:", 2 * (length + width))


x = 10
y = 5

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

print(x > 0 and y > 0)
print(x > 0 or y < 0)
print(not(x > 0))