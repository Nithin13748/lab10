import unittest
from addition import a,b

class TestAddition(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(a+b,30)
if __name__ == "__main__":
    unittest.main()