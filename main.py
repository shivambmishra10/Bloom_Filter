import math
class BloomFilter:
    def __init__(self,size,hash_count):
        self.size = size
        self.hash_count = hash_count
        self.bit_array = [0] * size
    
    def check(self,item):
        idx = []
        for i in range(self.hash_count):
            idx.append(hash(item + str(i)) % self.size)
        return all(self.bit_array[i] == 1 for i in idx)
    
    def add(self,item):
        idx = []
        for i in range(self.hash_count):
            idx.append(hash(item + str(i)) % self.size)
        for i in idx:
            self.bit_array[i] = 1

def optimal_size(expected_elements, false_positive_rate):
    """Calculate optimal bit array size"""
    m = -(expected_elements * math.log(false_positive_rate)) / (math.log(2) ** 2)
    return int(m)

def optimal_hash_count(size, expected_elements):
    """Calculate optimal number of hash functions"""
    k = (size / expected_elements) * math.log(2)
    return int(k)

if __name__ == "__main__":
    expected = 1000
    fp_rate = 0.01
    print("Bloom Filter implementation")

    bf = BloomFilter(optimal_size(expected, fp_rate), optimal_hash_count(optimal_size(expected, fp_rate), expected))
    print("Bloom Filter created with size:", bf.size, "and hash count:", bf.hash_count)

    if not bf.check("Inception"):
        print("Inception is probably not in the set.")
        print("Adding Inception to the Bloom Filter.")
        bf.add("Inception")
    else:
         print("Inception is probably in the set.") 
    
    if bf.check("Inception"):
        print("Inception is probably in the set.")
  
    bf.add("The Matrix")
    bf.add("Interstellar")
    bf.add("The Dark Knight")
    print("Added The Matrix, Interstellar, and The Dark Knight to the Bloom Filter.")

    if bf.check("The Matrix"):
        print("The Matrix is probably in the set.")
    if bf.check("Interstellar"):
        print("Interstellar is probably in the set.")
    if bf.check("The Dark Knight"):
        print("The Dark Knight is probably in the set.")
    
    if not bf.check("Avatar"):
        print("Avatar is probably not in the set.") 
    
    if not bf.check("Titanic"):
        print("Titanic is probably not in the set.")
    
    if not bf.check("The Godfather"):
        print("The Godfather is probably not in the set.")
    
    if not bf.check("Pulp Fiction"):
        print("Pulp Fiction is probably not in the set.")

   
    # Add 100 items false positives test
    added = set()
    for i in range(1000):
        item = f"movie_{i}"
        bf.add(item)
        added.add(item)

    # Test 1000 items that were NOT added
    false_positives = 0
    for i in range(1000):
        test_item = f"test_{i}"
        if test_item not in added and bf.check(test_item):
            false_positives += 1
            print(f"False positive: {test_item}")

    fp_rate = false_positives / 1000
    print(f"False positive rate: {fp_rate:.2%}")

    import sys

    # Bloom Filter memory usage
    
    print("\nMemory usage comparison:")
    for i in range(1000):
        bf.add(f"item_{i}")

    bf_memory = sys.getsizeof(bf.bit_array)
    print(f"Bloom Filter: {bf_memory} bytes")

    # HashSet (regular Python set)
    hashset = set()
    for i in range(1000):
        hashset.add(f"item_{i}")

    hs_memory = sys.getsizeof(hashset)
    for item in hashset:
        hs_memory += sys.getsizeof(item)

    print(f"HashSet: {hs_memory} bytes")
    print(f"Space savings: {hs_memory / bf_memory:.1f}x")

