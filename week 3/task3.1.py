import math

def hypotenuse(a, b):
    return math.sqrt(a**2 + b**2)

print("Triangle 1:")
a1 = float(input("Leg 1: "))
b1 = float(input("Leg 2: "))

print("Triangle 2:")
a2 = float(input("Leg 1: "))
b2 = float(input("Leg 2: "))

h1 = hypotenuse(a1, b1)
h2 = hypotenuse(a2, b2)

print(f"Hypotenuse 1 = {h1:.3f}, Hypotenuse 2 = {h2:.3f}")
if h1 > h2:
    print("First hypotenuse is greater.")
elif h1 < h2:
    print("Second hypotenuse is greater.")
else:
    print("Hypotenuses are equal.")