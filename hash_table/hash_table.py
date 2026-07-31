# Build a hash table
# freeCodeCamp Python Project
# Implementing a Hash Table in python

class HashTable:
    def __init__(self):
        self.collection = {}
    
    def hash(self, string: str):
        total = 0
        for c in string:
            total += ord(c)
        return total

    def add(self, key, value):
        hashed_key = self.hash(key)
        if hashed_key in self.collection:
            self.collection[hashed_key][key] = value
        else:    
            self.collection[hashed_key] = {key: value}

    def remove(self, key):
        hashed_key = self.hash(key)
        if hashed_key in self.collection:
            bucket = self.collection[hashed_key]
            if key in bucket:
                bucket.pop(key)

    def lookup(self, key):
        hashed_key = self.hash(key)
        if hashed_key not in self.collection:
            return None

        bucket = self.collection[hashed_key]
        if key not in bucket:
            return None
            
        return bucket[key]

# Test Case
hash1 = HashTable()

# Adding key-value into hash
print(hash1.hash('golf'))
hash1.add('golf', 'sport')
print(hash1.collection)

# Adding key-value with the same index (hashed key)
hash1.add('dear', 'friend')
hash1.add('read', 'book')
print(hash1.collection)

# Remove key from the same index (hashed key)
hash1.remove('dear')
print(hash1.collection)

# Lookup value
print(hash1.lookup('golf'))

# 'fcc' key exist and lookup function is looking for 'cfc' 
# 'fcc' and 'cfc' has the same hashed index (300), but because there is no key 'cfc' the lookup should return None
hash2 = HashTable()
hash2.add('fcc', 'coding')
print(hash2.lookup('cfc'))