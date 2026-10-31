# max heap built on a list for learning purposes


class MaxHeap:
    def __init__(self):
        self._data = []

    def _parent(self, i):
        return (i - 1) // 2

    def _left_child(self, i):
        return 2 * i + 1

    def _right_child(self, i):
        return 2 * i + 2

    def _has_left_child(self, i):
        return self._left_child(i) < len(self._data)

    def _has_right_child(self, i):
        return self._right_child(i) < len(self._data)

    def _swap(self, i, j):
        self._data[i], self._data[j] = self._data[j], self._data[i]

    def insert(self, value):
        # add value to heap and restore heap property
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def _sift_up(self, i):
        # move element up until it's smaller than its parent
        while i > 0 and self._data[i] > self._data[self._parent(i)]:
            parent_idx = self._parent(i)
            self._swap(i, parent_idx)
            i = parent_idx

    def extract_max(self):
        # remove and return the max element
        if len(self._data) == 0:
            return None

        if len(self._data) == 1:
            return self._data.pop()

        max_value = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)

        return max_value

    def _sift_down(self, i):
        # move element down until it's larger than both children
        while self._has_left_child(i):
            larger_child_idx = self._left_child(i)

            if self._has_right_child(i):
                right_idx = self._right_child(i)
                if self._data[right_idx] > self._data[larger_child_idx]:
                    larger_child_idx = right_idx

            if self._data[i] >= self._data[larger_child_idx]:
                break

            self._swap(i, larger_child_idx)
            i = larger_child_idx

    def peek(self):
        # return max without removing it
        if len(self._data) == 0:
            return None
        return self._data[0]

    def get_array(self):
        # return copy of internal array for visualization
        return self._data.copy()

    def __len__(self):
        return len(self._data)

    def __str__(self):
        return f"maxheap({self._data})"


if __name__ == "__main__":
    heap = MaxHeap()

    values = [10, 4, 15, 20, 0, 30]
    print(f"inserting: {values}\n")

    for val in values:
        heap.insert(val)
        print(f"  insert {val:2d} -> {heap.get_array()}")

    print(f"\nheap: {heap}")
    print(f"max: {heap.peek()}")
    print(f"size: {len(heap)}")

    print("\nextracting all:\n")

    while len(heap) > 0:
        max_val = heap.extract_max()
        print(f"  extract {max_val:2d} -> {heap.get_array()}")
