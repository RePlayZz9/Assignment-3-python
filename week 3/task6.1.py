def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return abs(a * b) // gcd(a, b)

a = int(input("Enter first natural number: "))
b = int(input("Enter second natural number: "))

g = gcd(a, b)
l = lcm(a, b)

print(f"GCD({a}, {b}) = {g}")
print(f"LCM({a}, {b}) = {l}")