import unittest

from app import get_message


class TestPythonApp(unittest.TestCase):

    def test_application_message(self):
        self.assertEqual(
            get_message(),
            "Hello from Python Application!"
        )


if __name__ == "__main__":
    unittest.main()
