import unittest
from bill_split import split_bill, split_itemized


class TestSplitBill(unittest.TestCase):

    def test_even_split_no_tip(self):
        self.assertEqual(split_bill(100, 4), 25.0)

    def test_even_split_with_tip(self):
        self.assertEqual(split_bill(100, 4, tip_percent=20), 30.0)

    def test_rounding(self):
        # $10 split 3 ways = $3.33 each
        self.assertEqual(split_bill(10, 3), 3.33)

    def test_single_person(self):
        self.assertEqual(split_bill(50, 1, tip_percent=18), 59.0)


class TestSplitItemized(unittest.TestCase):

    def test_basic_itemized(self):
        items = {"Alice": [10, 5], "Bob": [20]}
        result = split_itemized(items, ["Alice", "Bob"])
        self.assertEqual(result, {"Alice": 15.0, "Bob": 20.0})

    def test_person_with_no_items(self):
        items = {"Alice": [30]}
        result = split_itemized(items, ["Alice", "Bob"])
        self.assertEqual(result["Bob"], 0.0)


if __name__ == "__main__":
    unittest.main()
