import math

a = int(input("Enter the length of the first leg: "))
b = int(input("Enter the length of the second leg: "))

c = math.sqrt(a**2 + b**2)
area = (a * b) / 2

print(f"The length of the hypotenuse is: {c:.2f}")
print(f"The area of the triangle is: {area}")

print("-" * 30)

total_seconds = int(input("Enter the number of seconds: "))

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print(f"{total_seconds} seconds is {hours} hours, {minutes} minutes, {seconds} seconds")