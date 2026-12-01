import numpy as np

# Adjacency matrix (row = from, column = to)
#                  A  B  C
graph = np.array([
    [0, 1, 1],   # A -> B, C
    [0, 0, 1],   # B -> C
    [1, 0, 0]    # C -> A
], dtype=float)

n = len(graph)

# Initialize PageRank
PR = np.ones(n) / n

# Damping factor
d = 0.85

# Number of iterations
iterations = 10

# Calculate PageRank
for i in range(iterations):
    new_PR = np.zeros(n)
    for j in range(n):
        for k in range(n):
            if graph[k][j] == 1:
                out_links = np.sum(graph[k])
                new_PR[j] += PR[k] / out_links
    PR = (1 - d) / n + d * new_PR

# Display results
print("PageRank Scores:")
for i in range(n):
    print("Page", chr(65 + i), ":", round(PR[i], 4))
