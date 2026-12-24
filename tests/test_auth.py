import unittest

from inventory.auth import can_edit


class AuthTest(unittest.TestCase):
    def test_admin_can_edit(self):
        self.assertTrue(can_edit("admin"))

    def test_editor_can_edit(self):
        self.assertTrue(can_edit("editor"))

    def test_partial_role_cannot_edit(self):
        self.assertFalse(can_edit("min"))


if __name__ == "__main__":
    unittest.main()
