from typing import List

class Slot:
    """Slot class"""
    # contains the key, value and whether it is empty
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def get_key(self):
        return self.key

    def get_value(self):
        return self.value

    def set_value(self, value):
        self.value = value

    def get_attributes(self):
        return (self.key, self.value)

class HashTable:
    """Hash table class"""
    # just contain an array of slots
    
    # also num items and num slots

    def __init__(self, num_items):

        if num_items <= 0:
            raise ValueError("capacity >= 1")

        self.slots: List[Slot] = [None] * num_items
        self.num_items = num_items
        self.num_slots = num_items # num slots is the current remaining number of slots


    def hash(self,key):
        """minimalistic hash function"""
        return key % self.num_items

    def _idx(self, base: int, offset: int = 0) -> int:
        return (base + offset) % self.num_items

    def insert(self, key,value):
        """insert function"""
        hashed_key = self.hash(key)

        # finds the next empty slot
        for i in range(self.num_items):
            j = self._idx(hashed_key, i)
            curr = self.slots[j]

            if curr is None:
                break

            if curr.key == key:
                curr.set_value(value)
                return
        else: # no break: every slot was checked and none were empty
            raise ValueError("hash table is full")

        self.slots[j] = (Slot(key,value))
        self.num_slots -= 1


    def search(self, key):
        """search function"""
        hashed_key = self.hash(key)

        if self.slots[self._idx(hashed_key)]:
            return None

        # counter = self.num_items
        for i in range(self.num_items):
            slot = self.slots[self._idx(hashed_key, i)]
            if slot is None:
                raise ValueError("key not found")
            if slot.get_key() == key:
                return slot.get_value()

        raise ValueError("key not found")

    def delete(self, key):
        hashed_key = self.hash(key)
        found = False
        start = None

        for i in range(self.num_items):
            idx = self._idx(hashed_key, i)
            slot = self.slots[idx]
            if slot is None:
                return
            if slot.get_key() == key:
                found = True
                self.slots[idx] = None
                self.num_slots += 1
                start = self._idx(idx, 1)
                break

        if not found:
            return

        count = 0
        for i in range(self.num_items):
            if self.slots[self._idx(start, i)] is None:
                break
            count += 1

        for i in range(count):
            idx = self._idx(start, i)
            curr_key, curr_val = self.slots[idx].get_attributes()
            self.slots[idx] = None
            self.insert(curr_key, curr_val)
            self.num_slots += 1
