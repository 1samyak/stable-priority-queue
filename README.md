# Stable Priority Queue

A stable min-priority queue with unique task keys, priority replacement, cancellation and bounded stale-entry storage.

## Use

Python 3.10+; no external dependencies. From this directory:

```python
from stable_queue import StableQueue

queue = StableQueue()
queue.put("index", 10)
queue.put("fetch", 2)
queue.put("index", 1)
assert queue.pop() == ("index", 1)
assert queue.pop() == ("fetch", 2)
```

## Tests

```sh
python -m unittest -v
```

## Design and limitations

Lower numbers pop first. Equal priorities preserve insertion order; updating an existing task places its replacement later among ties. Heap entries are invalidated lazily, with periodic rebuilding to cap stale storage. Insert and pop typically take O(log n); occasional rebuilding and removal of stale entries increase individual operation latency. Hashable tasks only; not thread-safe or persistent.

## License

MIT.
