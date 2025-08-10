print(" \n What is the cicumference?")
print(" \n The formula 2πr calculates a circle's circumference using its radius (r). \n π is approximately 3.14.\n ")

import math

def circumference(radius):

    return 2 * math.pi * radius

r = float(input("Enter the radius of the circle: "))

result = circumference(r)

print(f"The circumference of the circle is: {result}")
