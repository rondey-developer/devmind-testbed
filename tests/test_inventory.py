import unittest

from inventory import add, most_stocked, remove, restock_needed, to_csv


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

    def test_add_existing_item(self):
        self.assertEqual(add({"a": 2}, "a", 3), {"a": 5})

    def test_add_non_positive(self):
        with self.assertRaises(ValueError):
            add({"a": 1}, "a", 0)

    def test_most_stocked_single_item(self):
        self.assertEqual(most_stocked({"a": 3}), "a")

    def test_most_stocked_empty(self):
        with self.assertRaises(ValueError):
            most_stocked({})

    def test_to_csv_sorted_with_header(self):
        self.assertEqual(
            to_csv({"pear": 2, "apple": 4}),
            "name,qty\r\napple,4\r\npear,2\r\n",
        )

    def test_to_csv_escapes_csv_fields(self):
        self.assertEqual(
            to_csv({"red, apple": 1}),
            'name,qty\r\n"red, apple",1\r\n',
        )


if __name__ == "__main__":
    unittest.main()
