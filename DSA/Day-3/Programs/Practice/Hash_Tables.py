class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        self.table[index].append((key, value))

    def search(self, key):
        index = self.hash_function(key)

        for stored_key, value in self.table[index]:
            if stored_key == key:
                return value

        return "Key not found"

    def display(self):
        for index, bucket in enumerate(self.table):
            print(index, ":", bucket)

ht = HashTable(5)
ht.insert(10, "Sandy")
ht.insert(15, "Rahul")
ht.insert(20, "Priya")
ht.display()

print("Search 15:", ht.search(15))