class LinkedEntry:
    def __init__(self, key, value, next_entry=None):
        self.key = key
        self.value = value
        self.next = next_entry

class Hashtable:
    def __init__(self, M=10):
        self.table = [None]*M
        self.M = M
        self.N = 0 #initially table is empty, so N entries
    
    def get(self, key):
        hc = hash(key) % self.M
        entry = self.table[hc]
        while entry is not None:
            if entry.key == key:
                return entry.value #if requested key matches current key return the value
            entry = entry.next # move on to the next
        raise KeyError(key)
    
    def put(self, key, value):
        hc = hash(key) % self.M
        entry = self.table[hc]
        while entry is not None:
            if entry.key == key:
                entry.value = value # if requested key matches current key  update the value
                return
            entry = entry.next # move on
        
        new_entry = LinkedEntry(key, value, self.table[hc])
        self.table[hc] = new_entry
        self.N += 1 # increment the number of (key, value) pairs

    def remove(self, key):
        hc = hash(key) % self.M
        entry = self.table[hc]
        prev_entry = None
        while entry is not None:
            if entry.key == key:
                if prev_entry is None:
                    self.table[hc] = entry.next #remove by updating head of the list
                else:
                    prev_entry.next = entry.next #bypass by moving on
                self.N -= 1 #decrement the number of (key, value) pairs
                return entry.value #return the removed value...like dict.pop
            prev_entry = entry
            entry = entry.next    
        raise KeyError(key)

        
class MyHashMap:

    def __init__(self):
        self.data = [-1]*1000001

    def put(self, key: int, value: int) -> None:
        self.data[key] = value

        
    def get(self, key: int) -> int:
        return self.data[key]
        

    def remove(self, key: int) -> None:
        self.data[key] = -1
        

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)