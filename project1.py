from collections import OrderedDict


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()


    # Get value
    def get(self, key):

        if key not in self.cache:
            return -1

        # Move key to end (most recently used)
        self.cache.move_to_end(key)

        return self.cache[key]


    # Put key-value
    def put(self, key, value):

        if key in self.cache:
            # Update and mark as recently used
            self.cache.move_to_end(key)

        self.cache[key] = value

        # Remove least recently used
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


    # Show cache state
    def show(self):
        print("Cache:", dict(self.cache))


# Interactive program
if __name__ == "__main__":

    capacity = int(input("Enter capacity: "))
    lru = LRUCache(capacity)

    while True:

        cmd = input("\nCommand (put/get/show/exit): ").lower()

        if cmd == "put":
            key = input("Key: ")
            value = input("Value: ")
            lru.put(key, value)

        elif cmd == "get":
            key = input("Key: ")
            result = lru.get(key)
            print("Result:", result)

        elif cmd == "show":
            lru.show()

        elif cmd == "exit":
            break

        else:
            print("Invalid command")