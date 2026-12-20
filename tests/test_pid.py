import unittest
from control.pid import PID


class TestPID(unittest.TestCase):

    def test_pid_output(self):
        pid = PID(1.0, 0.1, 0.01)

        output = pid.compute(100, 80, 1)

        self.assertAlmostEqual(output, 22.2)

    def test_zero_error(self):
        pid = PID(1.0, 0.1, 0.01)

        output = pid.compute(100, 100, 1)

        self.assertEqual(output, 0)


if __name__ == "__main__":
    unittest.main()
