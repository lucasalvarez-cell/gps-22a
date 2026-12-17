"""Tests unitaris de les funcions de transform.py"""
import unittest
import transform


class TestStringMethods(unittest.TestCase):
    """Proves de les transformacions de text"""

    def test_is_upper(self):
        """Converteix el text a majúscules"""
        sting = transform.to_upper_case("hello")
        self.assertEqual(sting, "HELLO")

    def test_is_lower(self):
        """Converteix el text a minúscules"""
        sting = transform.to_lower_case("HELLO")
        self.assertEqual(sting, "hello")

    def test_is_capitalize(self):
        """Posa la primera lletra en majúscula i la resta en minúscula"""
        sting = transform.to_capitalize("HELLO")
        self.assertEqual(sting, "Hello")


if __name__ == '__main__':
    unittest.main()
