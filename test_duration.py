import unittest

from duration import parse_duration


class ParseDurationTest(unittest.TestCase):
    def test_hours_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_space_between_parts(self):
        self.assertEqual(parse_duration("1h 30m"), 5400)

    def test_surrounding_whitespace(self):
        self.assertEqual(parse_duration(" 45s "), 45)

    def test_uppercase(self):
        self.assertEqual(parse_duration("1H30M5S"), 5405)

    def test_minutes_only(self):
        self.assertEqual(parse_duration("90m"), 5400)

    def test_zero_seconds(self):
        self.assertEqual(parse_duration("0s"), 0)

    def test_hours_and_seconds(self):
        self.assertEqual(parse_duration("2h5s"), 7205)

    def test_invalid(self):
        for text in ["", "30", "m", "1m1h", "1h1h", "-5m", "1.5h", "10 m"]:
            with self.subTest(text=text):
                with self.assertRaises(ValueError) as ctx:
                    parse_duration(text)
                self.assertIn("invalid duration", str(ctx.exception))
                self.assertEqual(str(ctx.exception), "invalid duration: " + repr(text))


if __name__ == "__main__":
    unittest.main()
