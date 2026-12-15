import unittest

from mirror import Board


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.b = Board()

    def test_post_and_claim(self):
        item_id = self.b.post("Brass key", "Found near the tavern door", "alice")
        self.assertEqual(item_id, 1)
        self.assertEqual((self.b.count(), self.b.open_count()), (1, 1))
        self.b.claim(item_id, "bob")
        self.assertEqual(self.b.open_count(), 0)

    def test_double_claim_rejected(self):
        item_id = self.b.post("Hat", "Green hat", "alice")
        self.b.claim(item_id, "bob")
        with self.assertRaises(ValueError):
            self.b.claim(item_id, "carol")

    def test_missing_item_rejected(self):
        with self.assertRaises(ValueError):
            self.b.claim(999, "bob")

    def test_validation_caps(self):
        with self.assertRaises(ValueError):
            self.b.post("", "desc", "alice")
        with self.assertRaises(ValueError):
            self.b.post("x" * 81, "desc", "alice")
        with self.assertRaises(ValueError):
            self.b.post("title", "x" * 281, "alice")
        with self.assertRaises(ValueError):
            self.b.post("title", "desc", "x" * 41)

    def test_render_board_and_detail(self):
        self.assertIn("No notices yet", self.b.render(""))
        item_id = self.b.post("Brass | key", "Found\nnear door", "alice")
        board = self.b.render("")
        self.assertIn("Tavern Lost & Found", board)
        self.assertIn("Brass / key", board)  # pipe sanitized
        self.b.claim(item_id, "bob")
        self.assertIn("claimed by bob", self.b.render("1"))
        self.assertIn("Not found", self.b.render("999"))


if __name__ == "__main__":
    unittest.main()
