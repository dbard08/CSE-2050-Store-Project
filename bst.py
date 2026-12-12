class BSTNode:
    """Binary Search Tree node keyed by price, storing products at that price."""

    def __init__(self, key, value):
        """Initialize a BST node with a price key and list of products."""
        self.key = key
        self.value = list(value) if isinstance(value, list) else [value]
        self.left = None
        self.right = None
        self.weight = 1

    def _recompute_weight(self):
        """Recompute subtree weight from left and right child weights."""
        left_w = self.left.weight if self.left is not None else 0
        right_w = self.right.weight if self.right is not None else 0
        self.weight = 1 + left_w + right_w

    def get(self, key):
        """Return the BSTNode for key, or raise KeyError if not present."""
        if key == self.key:
            return self
        if key < self.key:
            if self.left is None:
                raise KeyError(key)
            return self.left.get(key)
        if self.right is None:
            raise KeyError(key)
        return self.right.get(key)

    def put(self, key, value):
        """Insert value at key, update weights, and rotate if 4x unbalanced."""
        items = list(value) if isinstance(value, list) else [value]

        if key == self.key:
            self.value.extend(items)
            self._recompute_weight()
            return self

        if key < self.key:
            if self.left is None:
                self.left = BSTNode(key, items)
            else:
                self.left = self.left.put(key, items)
        else:
            if self.right is None:
                self.right = BSTNode(key, items)
            else:
                self.right = self.right.put(key, items)

        self._recompute_weight()

        left_w = self.left.weight if self.left is not None else 0
        right_w = self.right.weight if self.right is not None else 0

        # Rotate when one side is at least 4x heavier. Against an empty side,
        # short chains (1 or 2 nodes) are left alone; 3+ nodes triggers rotation.
        if left_w >= 3 and left_w >= 4 * right_w:
            return self.rotate_right(None)
        if right_w >= 3 and right_w >= 4 * left_w:
            return self.rotate_left(None)

        return self

    def floor(self, key):
        """Return the node with the greatest key <= key, or None."""
        if key < self.key:
            return self.left.floor(key) if self.left is not None else None
        if key == self.key:
            return self
        right_floor = self.right.floor(key) if self.right is not None else None
        return right_floor if right_floor is not None else self

    def ceil(self, key):
        """Return the node with the smallest key >= key, or None."""
        if key > self.key:
            return self.right.ceil(key) if self.right is not None else None
        if key == self.key:
            return self
        left_ceil = self.left.ceil(key) if self.left is not None else None
        return left_ceil if left_ceil is not None else self

    def _min_node(self):
        """Return the leftmost node in this subtree."""
        curr = self
        while curr is not None and curr.left is not None:
            curr = curr.left
        return curr

    def remove(self, key):
        """Remove key while keeping BST order and weights (no rotations)."""
        if key < self.key:
            if self.left is not None:
                self.left = self.left.remove(key)
        elif key > self.key:
            if self.right is not None:
                self.right = self.right.remove(key)
        else:
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left

            # Two children: copy in the in-order successor, then delete it.
            successor = self.right._min_node()
            self.key = successor.key
            self.value = list(successor.value)
            self.right = self.right.remove(successor.key)

        self._recompute_weight()
        return self

    def rotate_left(self, parent):
        """Rotate left around self, attach to parent if given, return new root."""
        new_root = self.right
        if new_root is None:
            return self

        self.right = new_root.left
        new_root.left = self

        self._recompute_weight()
        new_root._recompute_weight()

        if parent is not None:
            if parent.left is self:
                parent.left = new_root
            elif parent.right is self:
                parent.right = new_root
            parent._recompute_weight()

        return new_root

    def rotate_right(self, parent):
        """Rotate right around self, attach to parent if given, return new root."""
        new_root = self.left
        if new_root is None:
            return self

        self.left = new_root.right
        new_root.right = self

        self._recompute_weight()
        new_root._recompute_weight()

        if parent is not None:
            if parent.left is self:
                parent.left = new_root
            elif parent.right is self:
                parent.right = new_root
            parent._recompute_weight()

        return new_root