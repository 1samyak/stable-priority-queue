# Stable priority queue

A worker has queued a low-priority index rebuild, but a failed sync now makes the rebuild urgent. Rather than adding a duplicate task, update its existing priority. `StableQueue` supports replacement and cancellation by task key, with FIFO order for equal priorities.

## Example

Python 3.10+, standard library:

```python
from stable_queue import StableQueue
q = StableQueue()
q.put("index", 10)
q.put("fetch", 2)
q.put("obsolete", 0)
q.put("index", 1)
q.cancel("obsolete")
print(q.pop(), q.pop())
```

```text
('index', 1.0) ('fetch', 2.0)
```

Lower numeric priorities run first. Replacing a task resets its tie order. Tasks must be hashable and priorities finite. The heap invalidates old entries lazily and rebuilds periodically to bound stale storage. Most heap operations are O(log n); stale-entry cleanup and compaction can add work. Not thread-safe or persistent.

```sh
python -m unittest -v
```

MIT.
