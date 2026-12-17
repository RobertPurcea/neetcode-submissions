class MyHashSet:
    def __init__(self):
        self.state = {}

    def add(self, key: int) -> None:
        self.state[key] = True

    def remove(self, key: int) -> None:
        if key in self.state:
            del self.state[key]

    def contains(self, key: int) -> bool:
        return key in self.state


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)