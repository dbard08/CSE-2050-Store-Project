class PriorityEntry:
    def __init__(self, item, priority):
        self.item = item 
        self.priority = priority 
        self.sequence = 0
class HeapPriorityQueue:
    def __init__(self):
        self._enttires = []
        self._counter = 0

    def insert(self, item, priority):
        if priority not in (1,2,3):
            raise ValueError("Priority must be 1, 2, or 3.")

        entry =PriorityEntry(item, priority)
        entry.sequence = self._counter 
        self._counter += 1 
        self._entries.append(entry)
        self._upheap(len(self._entries) - 1)
    def _comes_before(self, first, second):
        if first.priority < second.priority:
            return True 

        if first.priority == second.priority:
            return first.sequence < second.sequence 
        return False 
    def _upheap(self, index):
        while index > 0:
            parent = (index - 1)// 2
            if self._comes_before(
                self._entires[index],
                self._entries[parent]
            ):
                self._entries[index], self._entries[parent] = (
                    self._entries[parent],
                    self._entries[index]
                )

                index = parent 
            else:
                break

    def find_min(self):
        if self.is_empty():
            raise IndexError("Priority queue is empty.")

        return self._entries[0].item

    def remove_min(self):
        if self.is_empty():
            raise IndexError("Priority queue is empty.")
        if len(self._entires) == 1:
            return self._entries.pop().item
        minimum = self._entries[0]

        self._entries[0] = self._entries.pop()
        self._downheap(0)
        return minimum.item
    def _downheap(self, index):
        size = len(self._entries)
        while True:
            left = 2 *index + 1 
            right = 2* index + 2 
            smallest = index
            if left < size and self._comes_before( 
                self._entries[left], 
                self._entries[smallest]
            ):
                smallest = left 
            if right <size and self._comes_before(
                self._entries[right],
                self._entries[smallest]
            ):
                smallest = right 
            if smallest == index:
                break
            self._entries[index], self._entries[smallest] = (
                self._entries[smallest],
                self._entries[index]
            )
            index = smallest 

    def __len__(self):
        return len(self._entries)

    def is_empty(self):
        return len(self._entires) == 0