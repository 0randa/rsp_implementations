"""linked list."""

# TODO: design and implement.
class List:
    """A singly linked-list node."""
    def __init__(self, val=0, next=None):
        """Create a node with a value and next pointer.

        Time complexity: O(1).
        """
        self.val = val
        self.next = next

def create_node(value) -> List:
    """Create a node containing the value.

    Time complexity: O(1).
    """
    return List(value)


def insert(head: List | None, index: int, value: int) -> List:
    """Insert a value before the given index.

    Time complexity: O(n).
    """
    if index < 0:
        raise ValueError("index must not be negative")

    i = 0
    curr = head
    if head is None:
        if index > 0:
            raise IndexError("index out of range")
        return create_node(value)

    if index == 0:
        new_head = create_node(value)
        new_head.next = head
        return new_head


    # 7 -> 8 -> 6 -> 19
    # i = 0, curr = 7
    while i < index - 1 and curr.next is not None:
        i += 1
        curr = curr.next

    if i < index - 1:
        raise IndexError("index out of range")


    new_node = create_node(value)


    # 7 -> 8 -> 9
    # 5
    # curr = 8
    
    new_node.next = curr.next

    curr.next = new_node

    # new_node.next = curr.next
    # 8.next = 5
    # curr.next = new_node
    
    return head

def delete_value(head: List | None, value: int) -> List | None:
    """Delete the first node matching the value.

    Time complexity: O(n).
    """
    if head is None:
        return None
    if head.val == value:
        return head.next

    curr, prev = head, None

    # 7 -> 8 -> 42 -> 6 -> 19

    # 7.next != None
    # 7 != 8

    # prev = 7
    # curr = 8

    while curr is not None:
        if curr.val == value:
            prev.next = curr.next
            return head

        prev = curr
        curr = curr.next

    return head

            

def delete_at(head: List | None, index: int) -> List | None:
    """Delete the node at the given index.

    Time complexity: O(n).
    """
    if index < 0:
        raise ValueError("index must not be negative")

    if head is None:
        return None

    if index == 0:
        return head.next

    i = 0
    curr = head
    while i < index - 1 and curr.next is not None:
        i += 1
        curr = curr.next

    if curr.next is None:
        raise IndexError("index out of range")

    curr.next = curr.next.next
    return head

def append(head: List | None, value: int) -> List:
    """Add a value to the end of the list.

    Time complexity: O(n).
    """
    if head is None:
        return create_node(value)

    curr = head

    while curr.next is not None:
        curr = curr.next 

    curr.next = create_node(value)
    return head


def prepend(head: List | None, value: int) -> List:
    """Add a value to the start of the list.

    Time complexity: O(1).
    """
    new_node = create_node(value)
    if head is None:
        return new_node

    new_node.next = head

    return new_node
    

def search(head: List | None, value: int) -> List | None:
    """Return the first matching node, or None.

    Time complexity: O(n).
    """
    curr = head
    while curr is not None:
        if curr.val == value:
            return curr
        curr = curr.next
    return None

