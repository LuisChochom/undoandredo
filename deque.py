class Deque:
    def __init__(self):
        self._items = []

    def add_front(self, item):
        self._items.append(item)

    def add_rear(self, item):
        self._items.insert(0, item)

    def remove_front(self):
        if self.is_empty():
            return None
        return self._items.pop()

    def remove_rear(self):
        if self.is_empty():
            return None
        return self._items.pop(0)

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def get_items(self):
        return list(self._items)