class PriorityEntry:
    """Stores an item, its integer priority, and its insertion sequence."""

    def __init__(self, item, priority):
        """Initialize a priority entry."""
        self.item = item
        self.priority = priority
        self.sequence = 0


class HeapPriorityQueue:
    """Min-heap priority queue where smaller priority numbers come first."""

    def __init__(self):
        """Initialize an empty heap and insertion counter."""
        self._entries = []
        self._counter = 0

    def insert(self, item, priority):
        """Insert item with priority (1, 2, or 3) and restore min-heap order."""
        if priority not in (1, 2, 3):
            raise ValueError("Priority must be 1, 2, or 3.")

        entry = PriorityEntry(item, priority)
        entry.sequence = self._counter
        self._counter += 1
        self._entries.append(entry)
        self._upheap(len(self._entries) - 1)

    def _comes_before(self, first, second):
        """Return True if first has higher priority (smaller number, then FIFO)."""
        if first.priority < second.priority:
            return True
        if first.priority == second.priority:
            return first.sequence < second.sequence
        return False

    def _upheap(self, index):
        """Move entry at index up until min-heap property is restored."""
        while index > 0:
            parent = (index - 1) // 2
            if self._comes_before(self._entries[index], self._entries[parent]):
                self._entries[index], self._entries[parent] = (
                    self._entries[parent],
                    self._entries[index],
                )
                index = parent
            else:
                break

    def find_min(self):
        """Return the highest-priority item without removing it, or None if empty."""
        if self.is_empty():
            return None
        return self._entries[0].item

    def remove_min(self):
        """Remove and return the highest-priority item, or None if empty."""
        if self.is_empty():
            return None
        if len(self._entries) == 1:
            return self._entries.pop().item

        minimum = self._entries[0]
        self._entries[0] = self._entries.pop()
        self._downheap(0)
        return minimum.item

    def _downheap(self, index):
        """Move entry at index down until min-heap property is restored."""
        size = len(self._entries)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < size and self._comes_before(self._entries[left], self._entries[smallest]):
                smallest = left
            if right < size and self._comes_before(self._entries[right], self._entries[smallest]):
                smallest = right
            if smallest == index:
                break

            self._entries[index], self._entries[smallest] = (
                self._entries[smallest],
                self._entries[index],
            )
            index = smallest

    def __len__(self):
        """Return the number of items in the priority queue."""
        return len(self._entries)

    def is_empty(self):
        """Return True if the priority queue has no items."""
        return len(self._entries) == 0