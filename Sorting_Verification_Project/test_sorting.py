import unittest
from sorting import StudentSorting


class TestStudentSorting(unittest.TestCase):

    def setUp(self):
        self.students = [
            "John",
            "Alice",
            "David",
            "Bob",
            "Emma"
        ]
        self.sorting = StudentSorting(self.students)

    def test_ascending_order(self):
        expected = [
            "Alice",
            "Bob",
            "David",
            "Emma",
            "John"
        ]
        self.assertEqual(self.sorting.ascending(), expected)

    def test_descending_order(self):
        expected = [
            "John",
            "Emma",
            "David",
            "Bob",
            "Alice"
        ]
        self.assertEqual(self.sorting.descending(), expected)


if __name__ == "__main__":
    unittest.main()