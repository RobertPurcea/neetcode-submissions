class MyHashMap:

    def __init__(self):
        self.keys = []
        self.values = []

    def put(self, key: int, value: int) -> None:
        index = self.keys.index(key) if key in self.keys else -1

        if index == -1:
            self.keys.append(key)
            self.values.append(value)
        else:
            self.values[index] = value

    def get(self, key: int) -> int:
        index = self.keys.index(key) if key in self.keys else -1

        if index == -1:
            return index
        else:
            return self.values[index]

    def remove(self, key: int) -> None:
        index = self.keys.index(key) if key in self.keys else -1

        if index == -1:
            return
        
        val = self.values[index]
        self.values.remove(val)
        self.keys.remove(key)
        




# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)