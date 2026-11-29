import unittest

from utils.identifiers import next_id


class NextIdTests(unittest.TestCase):
    def test_empty_collection_starts_at_one(self):
        self.assertEqual(next_id([]), 1)

    def test_sequential_ids_return_next_value(self):
        records = [{'id': 1}, {'id': 2}, {'id': 3}]
        self.assertEqual(next_id(records), 4)

    def test_gap_uses_value_after_maximum_id(self):
        records = [{'id': 1}, {'id': 3}]
        self.assertEqual(next_id(records), 4)

    def test_duplicate_ids_still_return_unused_next_value(self):
        records = [{'id': 21}, {'id': 21}, {'id': 23}]
        self.assertEqual(next_id(records), 24)


if __name__ == '__main__':
    unittest.main()
