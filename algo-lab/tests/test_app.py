import unittest
from app import AlgoLab

class TestAlgoLab(unittest.TestCase):
    def test_app_class_exists(self):
        # Dummy test - checks AlgoLab class exists
        self.assertTrue(callable(AlgoLab))

if __name__ == "__main__":
    unittest.main()
