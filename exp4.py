A = [[1, 2],
     [3, 4]]

# Input vector
V = [10, 20]

# MAP PHASE
mapped = []
for i in range(len(A)):
    for j in range(len(V)):
        product = A[i][j] * V[j]
        mapped.append((i, product))
print("Map Output:", mapped)

# REDUCE PHASE
result = {}
for row, value in mapped:
    if row not in result:
        result[row] = 0
    result[row] += value

# Final Output
print("\nFinal Result:")
for row in result:
    print("Row", row, ":", result[row])
