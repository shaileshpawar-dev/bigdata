# Experiment 9: Bloom Filter

class BloomFilter:
    def __init__(self, size):
        self.size = size
        self.bit_array = [0] * size

    def hash1(self, item):
        return sum(ord(c) for c in item) % self.size

    def hash2(self, item):
        return sum(ord(c) * 2 for c in item) % self.size

    def insert(self, item):
        index1 = self.hash1(item)
        index2 = self.hash2(item)
        self.bit_array[index1] = 1
        self.bit_array[index2] = 1

    def search(self, item):
        index1 = self.hash1(item)
        index2 = self.hash2(item)
        return (self.bit_array[index1] == 1 and
                self.bit_array[index2] == 1)


# Create Bloom Filter
bf = BloomFilter(10)

# Insert elements
bf.insert("apple")
bf.insert("banana")
bf.insert("mango")

# Display bit array
print("Bit Array:", bf.bit_array)

# Search elements
print("Apple:", bf.search("apple"))
print("Banana:", bf.search("banana"))
print("Orange:", bf.search("orange"))
