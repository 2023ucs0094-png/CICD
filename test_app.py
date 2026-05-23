import io
import unittest
from contextlib import redirect_stdout
import app

class TestApp(unittest.TestCase):
    def test_output(self):
        f = io.StringIO()
        with redirect_stdout(f):
            app.main()

        output = f.getvalue().strip().splitlines()
        expected = [str(i) for i in range(1, 101)]
        self.assertEqual(output, expected)

if __name__ == "__main__":
    unittest.main()