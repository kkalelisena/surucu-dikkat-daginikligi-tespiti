import unittest

from src.class_config import CLASS_NAMES_TR, RISK_LEVELS, get_class_name, get_risk_level


class ClassConfigTests(unittest.TestCase):
    def test_all_ten_classes_are_defined(self):
        self.assertEqual(set(CLASS_NAMES_TR), {f"c{i}" for i in range(10)})

    def test_each_class_has_a_risk_level(self):
        self.assertEqual(set(CLASS_NAMES_TR), set(RISK_LEVELS))

    def test_safe_driving_is_low_risk(self):
        self.assertEqual(get_risk_level("c0"), "Düşük")

    def test_unknown_class_is_rejected(self):
        with self.assertRaises(ValueError):
            get_class_name("c10")


if __name__ == "__main__":
    unittest.main()

