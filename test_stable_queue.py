import unittest
from stable_queue import StableQueue


class TestStableQueue(unittest.TestCase):
    def test_priority_and_ties(self):
        q = StableQueue()
        for task, priority in [("a", 4), ("b", 1), ("c", 1)]:
            q.put(task, priority)
        self.assertEqual([q.pop()[0] for _ in range(3)], ["b", "c", "a"])

    def test_update(self):
        q = StableQueue()
        q.put("a", 5)
        q.put("b", 2)
        q.put("a", 1)
        self.assertEqual(q.pop(), ("a", 1))
        self.assertEqual(q.pop(), ("b", 2))
        self.assertEqual(len(q), 0)

    def test_cancel_and_empty(self):
        q = StableQueue()
        q.put("a", 0)
        self.assertTrue(q.cancel("a"))
        self.assertFalse(q.cancel("a"))
        with self.assertRaises(IndexError):
            q.pop()

    def test_compaction(self):
        q = StableQueue()
        for priority in range(1000):
            q.put("x", priority)
        self.assertEqual(len(q), 1)
        self.assertLessEqual(len(q._heap), 34)
        self.assertEqual(q.pop(), ("x", 999))

    def test_mixed_type_tasks(self):
        q = StableQueue()
        q.put("a", 1)
        q.put(5, 1)
        self.assertEqual(q.peek(), ("a", 1))
        q.pop()
        self.assertEqual(q.pop(), (5, 1))

    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            StableQueue().put("a", float("nan"))


if __name__ == "__main__":
    unittest.main()
