"""binary tree."""

class Tree:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right


def insert(root: Tree | None, value: int) -> Tree:
    """Insert a value and return the root. Duplicates are not allowed.

    Time complexity: O(h), h = tree height.
    """

    if root is None:
        return Tree(value)

    # have a current pointer
    curr = root

    # also duplicates not allowed, so we will raise an error
    while True:
        if curr.val == value:
            raise ValueError("duplicate value!")

        if value < curr.val:
            if curr.left is None:
                curr.left = Tree(value)
                return root
            curr = curr.left
        else:
            if curr.right is None:
                curr.right = Tree(value)
                return root
            curr = curr.right
    # if the value is less than current AND curr.left != Null, walk left
    # if the value is greater than current AND curr.right != NUll, walk right

def insert_recursive(root: Tree | None, value: int) -> Tree:
    if not root:
        return Tree(value)
    
    if root.val == value:
        raise ValueError("duplicate value!")

    if value < root.val:
        root.left = insert_recursive(root.left, value)
    if value > root.val:
        root.right = insert_recursive(root.right, value)

    return root


def search(root: Tree | None, value: int) -> bool:
    """Return True if the value is in the tree.

    Time complexity: O(h).
    """
    if root is None:
        return False

    if root.val == value:
        return True

    # if its less than curr, go left
    # if its greater than curr, go right
    if value < root.val:
        return search(root.left, value)

    # i don't think we need the else statement
    return search(root.right, value)



def delete(root: Tree | None, value: int) -> Tree | None:
    """Delete a value and return the new root.

    Cases: leaf, one child, two children (replace with in-order successor).

    Time complexity: O(h).
    """
    # delete the root, then we find the smallest value in the right subtree, and promote that to be the root

    if root is None:
        return None


    if value < root.val:
        root.left = delete(root.left, value)
        return root

    elif value > root.val:
        root.right = delete(root.right, value)
        return root
    # 3 cases:

    # ok let's say we want to delete 2

    if root.left is None and root.right is None:
        return None

    elif not root.right:
        return root.left
    elif not root.left:
        return root.right
    elif root.left and root.right:

        # # version 1
        # succ = root.right
        # while succ.left:
        #     succ = succ.left

        # # ok this works, but ur replacing the value and then u delete the successor
        # root.val = succ.val
        # root.right = delete(root.right, succ.val)
        # # 


        # version 2
        succ_parent, succ = root, root.right
        while succ.left:
            succ_parent, succ = succ, succ.left

        if succ_parent is not root:
            succ_parent.left = succ.right 
            succ.right = root.right       
        succ.left = root.left             
        return succ




def main():
    print("hi")

if __name__ == "__main__":
    main()