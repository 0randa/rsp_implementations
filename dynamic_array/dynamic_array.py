"""Dynamic array."""


class DynamicArray:
    """A resizable array built on a fixed-size block."""

    def __init__(self, length=1):
        self.array = [None] * length
        self.length = 0 # length will be like the index of the last element 
        self.capacity = length


    def __len__(self):
        """Return the number of items."""
        return self.length

    def get(self, index):
        """Return the item at index."""
        # Should we handle negative indexing?
        if index >= len(self) or index < 0:
            raise IndexError("index out of range")

        return self.array[index]


    def set(self, index, value):
        """Replace the item at index."""
        if index >= len(self) or index < 0:
            raise IndexError("index out of range")

        self.array[index] = value

    def append(self, value):
        """Add an item to the end."""

        if len(self) == self.capacity:
            # resize
            self.capacity *= 2
            new_array = [None] * self.capacity

            for i in range(self.length):
                new_array[i] = self.array[i]

            self.array = new_array

        self.array[len(self)] = value
        self.length += 1


    def pop(self):
        """Remove and return the last item."""
        if len(self) <= 0:
            raise IndexError("pop from empty array")
        value = self.array[len(self) - 1]
        self.array[len(self) - 1] = None
        self.length -= 1

        return value



