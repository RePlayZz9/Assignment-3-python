def is_divisible_by_its_digits(x):
    original = x
    while x > 0:
        digit = x % 10
        if digit == 0 or original % digit != 0:
            return False
        x //= 10
    return True

n = int(input("Enter n: "))
result = [i for i in range(1, n + 1) if is_divisible_by_its_digits(i)]
print("Numbers:", result)