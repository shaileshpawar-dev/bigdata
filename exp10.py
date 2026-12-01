# Experiment 10: Apriori Algorithm

from itertools import combinations

# Transaction dataset
transactions = [
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter'],
    ['Milk', 'Bread'],
    ['Milk', 'Butter'],
    ['Milk', 'Bread', 'Butter']
]

min_support = 2

# Generate all unique items
items = set()
for transaction in transactions:
    items.update(transaction)

# Function to calculate support
def calculate_support(itemset):
    count = 0
    for transaction in transactions:
        if set(itemset).issubset(set(transaction)):
            count += 1
    return count

# Find frequent itemsets
for size in range(1, len(items) + 1):
    print("\nFrequent", size, "-itemsets:")
    for itemset in combinations(sorted(items), size):
        support = calculate_support(itemset)
        if support >= min_support:
            print(itemset, "Support:", support)
