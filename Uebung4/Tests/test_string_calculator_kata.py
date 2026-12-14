# BNFT, TMMH

"""
TDD-Template für String Calculator Kata
=======================================

TODO: Team B - Entwickelt String Calculator mit TDD!

String Calculator-Regeln:
- Leerer String → 0
- Ein String mit einer Zahl → diese Zahl
- Zwei Zahlen mit Komma getrennt → Summe
- Beliebig viele Zahlen → Summe aller
- Neue Zeilen als Trenner erlaubt: "1\n2,3" → 6
- Optional: Custom Delimiter: "//;\n1;2" → 3

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!

Autorschaft dokumentieren: Wer hat welchen TDD-Schritt gemacht?
"""


import pytest

from ..Code.string_calculator_kata import add


# TODO: Team B - Import nach erster Implementierung:
# from ..Code.string_calculator_kata import add


class TestStringCalculatorBasics:
    def test_empty_string_returns_zero(self):
        assert add("") == 0

    def test_single_number(self):
        assert add("1") == 1

    def test_two_numbers_with_comma(self):
        assert add("1,2") == 3

    def test_any_amount_of_numbers(self):
        assert add("1,2,3,4") == 10

    def test_newline_as_separator(self):
        assert add("1\n2,3") == 6


class TestStringCalculatorDelimiter:
    def test_custom_delimiter_as_parameter(self):
        assert add("1;2;3", ";") == 6

    def test_custom_delimiter_with_newline(self):
        assert add("1;2\n3", ";") == 6


class TestStringCalculatorEdgeCases:
    def test_negative_numbers_raise_value_error(self):
        with pytest.raises(ValueError) as error:
            add("1,-2,3,-4")
        assert "-2" in str(error.value)
        assert "-4" in str(error.value)

    def test_numbers_greater_than_1000_are_ignored(self):
        assert add("2,1001") == 2
        assert add("2,1000") == 1002
