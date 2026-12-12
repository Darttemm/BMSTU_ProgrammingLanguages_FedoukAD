from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab_work_09 import analyze


class RegexTests(unittest.TestCase):
    def test_overlap(self):
        matches = analyze("12.34 14:58 23.10.2026")
        self.assertEqual(matches[0], ["23.10.2026"])
        self.assertEqual(matches[1], ["12.34", "14:58"])
        self.assertEqual(matches[2], ["14", "58"])
        self.assertEqual(matches[3], ["12.34", "14", "58"])

    def test_numbers(self):
        matches = analyze("-5 +3 .75 4. 0")
        self.assertEqual(matches[2], ["-5", "+3", "4", "0"])
        self.assertEqual(matches[3], ["-5", "+3", ".75", "4.", "0"])

    def test_words(self):
        matches = analyze("abc12x aaaБББввв Ёлка Aster кт7 7тк")
        self.assertEqual(matches[4], ["12", "7", "7"])
        self.assertEqual(matches[5], ["БББ", "Ё", "A"])
        self.assertEqual(matches[6], ["кт7"])
        self.assertEqual(matches[7], ["Ёлка", "Aster"])
        self.assertEqual(matches[8], ["abc12x", "aaaБББввв", "Ёлка", "Aster"])


if __name__ == "__main__":
    unittest.main()
