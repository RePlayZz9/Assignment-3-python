def is_inside_circle(x, y, a, b, R):
    return (x - a)**2 + (y - b)**2 < R**2  

a = float(input("Circle center x (a): "))
b = float(input("Circle center y (b): "))
R = float(input("Radius R: "))

P = (float(input("P.x: ")), float(input("P.y: ")))
F = (float(input("F.x: ")), float(input("F.y: ")))
L = (float(input("L.x: ")), float(input("L.y: ")))

points = [P, F, L]
count = sum(1 for (x, y) in points if is_inside_circle(x, y, a, b, R))

print(f"Number of points inside the circle: {count}")