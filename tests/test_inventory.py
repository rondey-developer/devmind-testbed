import unittest

from inventory import add, most_stocked, remove, restock_needed, total_units


class InventoryTest(unittest.TestCase):
    def test_restock_strictly_below(self):
        self.assertEqual(restock_needed({"a": 1, "b": 5, "c": 4}, 5), ["a", "c"])

    def test_remove_ok(self):
        self.assertEqual(remove({"a": 3}, "a", 2), {"a": 1})

    def test_remove_too_many(self):
        with self.assertRaises(ValueError):
            remove({"a": 1}, "a", 2)

    def test_remove_non_positive(self):
        with self.assertRaises(ValueError):
            remove({"a": 1}, "a", 0)

    def test_add_missing_item(self):
        self.assertEqual(add({"a": 1}, "b", 3), {"a": 1, "b": 3})

    def test_add_non_positive(self):
        with self.assertRaises(ValueError):
            add({"a": 1}, "a", 0)

    def test_most_stocked_single_item(self):
        self.assertEqual(most_stocked({"a": 3}), "a")

    def test_most_stocked_empty(self):
        with self.assertRaises(ValueError):
            most_stocked({})

    def test_total_units(self):
        self.assertEqual(total_units({"a": 2, "b": 3}), 5)

    def test_total_units_empty(self):
        self.assertEqual(total_units({}), 0)


if __name__ == "__main__":
    unittest.main()
