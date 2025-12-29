def rectangle_area(a, b):
    return a * b

rectangles = []
for i in range(3):
    a = float(input(f"Rectangle {i+1}, side a: "))
    b = float(input(f"Rectangle {i+1}, side b: "))
    rectangles.append(rectangle_area(a, b))

print("Areas of rectangles:", rectangles)