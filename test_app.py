import unittest
from app import greet, farewell


class TestApp(unittest.TestCase):

    def test_greet(self):
        result = greet("Ron Babu")
        self.assertIn("Ron Babu", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Ron Babu")
        self.assertIn("Ron Babu", result)


if __name__ == "__main__":
    unittest.main()