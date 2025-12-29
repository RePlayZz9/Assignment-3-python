def area_rectangle(a, b):
    return a * b

def area_right_triangle(a, b):
    return a * b / 2

X = float(input("X: "))
Y = float(input("Y: "))
Z = float(input("Z: "))
T = float(input("T: "))

area = area_rectangle(X, Y) + area_right_triangle(Z, T)
print(f"Area = {area:.3f}")