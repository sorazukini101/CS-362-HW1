import unittest
from credit_card_validator import credit_card_validator


class TestCreditCardValidator(unittest.TestCase):
    """
    Test suite for credit_card_validator function using black box testing techniques.
    """

    def test1(self):
        """Verifies valid 16-digit Visa card with prefix 4 and correct check digit
        Selected using Partition Testing - valid Visa case"""
        self.assertTrue(credit_card_validator("4111111111111111"), True)

    def test2(self):
        """Verifies Visa prefix 4 with invalid length (15 digits)
        Selected using Boundary Value Testing - lower boundary for Visa length"""
        self.assertFalse(credit_card_validator("411111111111111"))

    def test3(self):
        """Verifies Visa prefix 4 with invalid length (17 digits)
        Selected using Boundary Value Testing - upper boundary for Visa length"""
        self.assertFalse(credit_card_validator("41111111111111112"))

    def test4(self):
        """Verifies Visa prefix 4 with valid length but invalid check digit
        Selected using Error Guessing - common error in Luhn algorithm implementation"""
        self.assertFalse(credit_card_validator("4111111111111112"))

    # AMERICAN EXPRESS TEST CASES

    def test5(self):
        """Verifies valid 15-digit American Express card with prefix 34
        Selected using Partition Testing - valid AmEx case with prefix 34"""
        self.assertTrue(credit_card_validator("341111111111111"))

    def test6(self):
        """Verifies valid 15-digit American Express card with prefix 37
        Selected using Partition Testing - valid AmEx case with prefix 37"""
        self.assertTrue(credit_card_validator("371111111111111"))

    def test7(self):
        """Verifies AmEx prefix 34 with invalid length (14 digits)
        Selected using Boundary Value Testing - lower boundary for AmEx length"""
        self.assertFalse(credit_card_validator("34111111111111"))

    def test8(self):
        """Verifies AmEx prefix 37 with invalid length (16 digits)
        Selected using Boundary Value Testing - upper boundary for AmEx length"""
        self.assertFalse(credit_card_validator("3711111111111112"))

    def test9(self):
        """Verifies invalid AmEx prefix 35 with valid length
        Selected using Boundary Value Testing - boundary between valid prefixes"""
        self.assertFalse(credit_card_validator("351111111111111"))

    def test10(self):
        """Verifies AmEx prefix 34 with valid length but invalid check digit
        Selected using Error Guessing - common error in Luhn algorithm implementation"""
        self.assertFalse(credit_card_validator("341111111111112"))

    def test11(self):
        """Verifies valid MasterCard with prefix 51
        Selected using Partition Testing - valid MC case with lower boundary prefix"""
        self.assertTrue(credit_card_validator("5111111111111111"))

    def test12(self):
        """Verifies valid MasterCard with prefix 55
        Selected using Partition Testing - valid MC case with upper boundary prefix"""
        self.assertTrue(credit_card_validator("5511111111111111"))

    def test13(self):
        """Verifies invalid MasterCard prefix 50 with valid length
        Selected using Boundary Value Testing - lower boundary of prefix range"""
        self.assertFalse(credit_card_validator("5011111111111111"))

    def test14(self):
        """Verifies invalid MasterCard prefix 56 with valid length
        Selected using Boundary Value Testing - upper boundary of prefix range"""
        self.assertFalse(credit_card_validator("5611111111111111"))

    def test15(self):
        """Verifies MC prefix 51 with invalid length (15 digits)
        Selected using Boundary Value Testing - lower boundary for MC length"""
        self.assertFalse(credit_card_validator("511111111111111"))

    def test16(self):
        """Verifies MC prefix 55 with invalid length (17 digits)
        Selected using Boundary Value Testing - upper boundary for MC length"""
        self.assertFalse(credit_card_validator("55111111111111112"))

    def test17(self):
        """Verifies valid MasterCard with prefix 2221
        Selected using Partition Testing - valid MC case with lower boundary prefix"""
        self.assertTrue(credit_card_validator("2221111111111111"))

    def test18(self):
        """Verifies valid MasterCard with prefix 2720
        Selected using Partition Testing - valid MC case with upper boundary prefix"""
        self.assertTrue(credit_card_validator("2720111111111111"))

    def test19(self):
        """Verifies invalid MasterCard prefix 2220 with valid length
        Selected using Boundary Value Testing - lower boundary of prefix range"""
        self.assertFalse(credit_card_validator("2220111111111111"))

    def test20(self):
        """Verifies invalid MasterCard prefix 2721 with valid length
        Selected using Boundary Value Testing - upper boundary of prefix range"""
        self.assertFalse(credit_card_validator("2721111111111111"))

    def test21(self):
        """Verifies MC prefix 2221 with valid length but invalid check digit
        Selected using Error Guessing - common error in Luhn algorithm implementation"""
        self.assertFalse(credit_card_validator("2221111111111112"))

    def test22(self):
        """Verifies empty string input
        Selected using Error Guessing - common edge case"""
        self.assertFalse(credit_card_validator(""))

    def test23(self):
        """Verifies card number of all zeros
        Selected using Error Guessing - common edge case"""
        self.assertFalse(credit_card_validator("0000000000000000"))

    def test24(self):
        """Verifies Visa prefix with leading zeros after prefix
        Selected using Error Guessing - potential parsing error"""
        self.assertFalse(credit_card_validator("4000000000000002"))

    def test25(self):
        """Verifies MC with prefix in the gap between 55 and 2221
        Selected using Partition Testing - testing gap between MC ranges"""
        self.assertFalse(credit_card_validator("6000000000000001"))

    def test26(self):
        """Verifies AmEx prefix 37 with valid length but invalid check digit
        Selected using Error Guessing - common error in Luhn algorithm implementation"""
        self.assertFalse(credit_card_validator("371111111111112"))

    def test27(self):
        """Verifies MC prefix 54 with valid length but invalid check digit
        Selected using Error Guessing - common error in Luhn algorithm implementation"""
        self.assertFalse(credit_card_validator("5411111111111112"))

    def test28(self):
        """Verifies Visa prefix with 19 digits (invalid length)
        Selected using Boundary Value Testing - testing upper extreme"""
        self.assertFalse(credit_card_validator("4111111111111111111"))

    def test29(self):
        """Verifies AmEx prefix with 10 digits (invalid length)
        Selected using Boundary Value Testing - testing lower extreme"""
        self.assertFalse(credit_card_validator("3411111111"))

    def test30(self):
        """Verifies MC prefix 2221 with invalid length (15 digits)
        Selected using Boundary Value Testing - testing length boundaries"""
        self.assertFalse(credit_card_validator("222111111111111"))

    def test31(self):
        """Verifies MC prefix 2720 with invalid length (17 digits)
        Selected using Boundary Value Testing - testing length boundaries"""
        self.assertFalse(credit_card_validator("27201111111111112"))

    def test32(self):
        """Verifies valid MC at lower boundary of second range (2221)
        Selected using Boundary Value Testing - exact boundary value"""
        # This should be a valid MasterCard number
        self.assertTrue(credit_card_validator("2221111111111111"))

    def test33(self):
        """Verifies valid MC at upper boundary of second range (2720)
        Selected using Boundary Value Testing - exact boundary value"""
        # This should be a valid MasterCard number
        self.assertTrue(credit_card_validator("2720111111111111"))

    def test34(self):
        """Verifies number with prefix between MC ranges (56-2220)
        Selected using Partition Testing - testing the gap between ranges"""
        self.assertFalse(credit_card_validator("1000111111111111"))

    def test35(self):
        """Verifies Visa-like prefix 49 which should be invalid
        Selected using Boundary Value Testing - testing near valid prefix"""
        self.assertFalse(credit_card_validator("4911111111111111"))

    def test36(self):
        """Verifies AmEx-like prefix 33 which should be invalid
        Selected using Boundary Value Testing - testing near valid prefix"""
        self.assertFalse(credit_card_validator("331111111111111"))


if __name__ == '__main__':
    unittest.main()