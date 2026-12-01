text = "Big data is big and data is useful"

# MAP PHASE
words = text.lower().split()
mapped = []
for word in words:
    mapped.append((word, 1))
print("Map Output:", mapped)

# REDUCE PHASE
result = {}
for word, count in mapped:
    if word not in result:
        result[word] = 0
    result[word] += count

print("\nWord Count:")
for word, count in sorted(result.items()):
    print(word, ":", count)
