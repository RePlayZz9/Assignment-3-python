def sum_and_mean(arr):
    s = sum(arr)
    mean = s / len(arr) if arr else 0
    return s, mean

arrays = []
for i in range(3):
    arr = list(map(int, input(f"Enter up to 15 integers for array {i+1} (space-separated): ").split()))
    if len(arr) > 15:
        arr = arr[:15]
    arrays.append(arr)

for i, arr in enumerate(arrays, 1):
    s, m = sum_and_mean(arr)
    print(f"Array {i}: sum = {s}, mean = {m:.2f}")