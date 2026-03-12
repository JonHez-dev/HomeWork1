#input() = a function that prompts the user to enter data returns the entered 
#           data as a string 


name = input("Name: ")

print(f"Hello {name}")

age = int(input("Age: "))

age = age+1

print(age)

length = float(input("Enter the length: "))
width = float(input("Enter width: "))

area = length * width

print(f"The area is: {area}cm")