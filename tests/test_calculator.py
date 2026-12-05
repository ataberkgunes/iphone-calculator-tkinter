import unittest

from calculator_engine import Calculator, evaluate


class EvaluationTests(unittest.TestCase):
    def test_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)

    def test_modulo_and_negative(self):
        self.assertEqual(evaluate("7 % 4"), 3)
        self.assertEqual(evaluate("2 * -3"), -6)

    def test_reject_non_arithmetic(self):
        for expression in ("abs(1)", "x", "2 ** 10", "True", "[1]"):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    evaluate(expression)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 / 0")


class CalculatorTests(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def enter(self, *keys):
        for key in keys:
            self.calculator.press(key)
        return self.calculator.display

    def test_calculation(self):
        self.assertEqual(self.enter("2", "+", "3", "*", "4", "="), "14")

    def test_decimal(self):
        self.assertEqual(self.enter(".", "5", ".", "+", ".", "5", "="), "1")

    def test_sign_toggle(self):
        self.assertEqual(self.enter("2", "*", "3", "+/-", "="), "-6")

    def test_operator_replacement(self):
        self.assertEqual(self.enter("8", "+", "/", "2", "="), "4")

    def test_new_input_after_result(self):
        self.assertEqual(self.enter("2", "+", "3", "=", "7"), "7")

    def test_continue_result(self):
        self.assertEqual(self.enter("2", "+", "3", "=", "*", "2", "="), "10")

    def test_backspace_after_result(self):
        self.assertEqual(self.enter("1", "2", "=", "BackSpace"), "12")

    def test_error_recovery(self):
        self.assertEqual(self.enter("1", "/", "0", "="), "Error")
        self.assertEqual(self.enter("7"), "7")

    def test_clear(self):
        self.assertEqual(self.enter("2", "+", "3", "=", "AC"), "0")
        self.assertEqual(self.calculator.history, "")

    def test_backspace_and_leading_zero(self):
        self.assertEqual(self.enter("0", "0", "5", "6", "BackSpace"), "5")


if __name__ == "__main__":
    unittest.main()
