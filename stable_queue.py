"""Task queue with priority updates and FIFO tie ordering."""
from heapq import heappop, heappush, heapify
from itertools import count
from math import isfinite


class StableQueue:
    def __init__(self):
        self._heap = []
        self._active = {}
        self._serial = count()

    def __len__(self):
        return len(self._active)

    def put(self, task, priority=0):
        """Insert or replace a hashable task; replacing resets tie order."""
        priority = float(priority)
        if not isfinite(priority):
            raise ValueError("priority must be finite")
        entry = (priority, next(self._serial), task)
        self._active[task] = entry
        heappush(self._heap, entry)
        self._compact()

    def cancel(self, task):
        """Return True if a task was present and cancelled."""
        present = task in self._active
        if present:
            del self._active[task]
            self._compact()
        return present

    def _compact(self):
        if len(self._heap) > 2 * len(self._active) + 32:
            self._heap = list(self._active.values())
            heapify(self._heap)

    def _trim(self):
        while self._heap:
            entry = self._heap[0]
            if self._active.get(entry[2]) is entry:
                return
            heappop(self._heap)

    def peek(self):
        self._trim()
        if not self._heap:
            raise IndexError("queue is empty")
        priority, _, task = self._heap[0]
        return task, priority

    def pop(self):
        task, priority = self.peek()
        heappop(self._heap)
        del self._active[task]
        self._compact()
        return task, priority
