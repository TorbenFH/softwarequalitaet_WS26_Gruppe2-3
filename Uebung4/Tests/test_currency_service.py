# BNFT, TMMH

"""
TDD-Template für Currency-API Service
=====================================

TODO: Team B - Implementiert get_exchange_rate_assessment() testgetrieben!

Aufgabe:
- Funktion ruft Currency-API auf (mocken!)
- Extrahiert Wechselkurs aus JSON
- Gibt Bewertung zurück basierend auf Kurs

Wechselkurs-Bewertungen (Beispiel: EUR → USD):
- < 0.90:     "sehr ungünstig"
- 0.90-0.99:  "ungünstig"
- 1.00-1.09:  "fair"
- 1.10-1.19:  "günstig"
- ≥ 1.20:     "sehr günstig"

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!

Dokumentiert eure Autorschaft: Wer hat welchen TDD-Schritt gemacht?
"""

import pytest
from unittest.mock import patch

from ..Code.currency_service import get_exchange_rate_assessment

# TODO: Team B - Import nach erster Implementierung:
# from ..Code.currency_service import get_exchange_rate_assessment


def test_fair_rate():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": 1.05}

        assert get_exchange_rate_assessment("EUR", "USD") == "fair"


def test_api_is_called_with_correct_url():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": 1.05}

        get_exchange_rate_assessment("EUR", "USD")

        mock_get.assert_called_once_with(
            "https://api.exchangerate.com/convert?from=EUR&to=USD"
        )


def test_very_unfavorable_rate():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": 0.85}

        assert get_exchange_rate_assessment("EUR", "USD") == "sehr ungünstig"


def test_unfavorable_rate():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": 0.95}

        assert get_exchange_rate_assessment("EUR", "USD") == "ungünstig"


def test_favorable_rate():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": 1.15}

        assert get_exchange_rate_assessment("EUR", "USD") == "günstig"


def test_very_favorable_rate():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": 1.25}

        assert get_exchange_rate_assessment("EUR", "USD") == "sehr günstig"


@pytest.mark.parametrize(
    "rate, expected",
    [
        (0.90, "ungünstig"),
        (1.00, "fair"),
        (1.10, "günstig"),
        (1.20, "sehr günstig"),
    ],
)
def test_boundary_values(rate, expected):
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"rate": rate}

        assert get_exchange_rate_assessment("EUR", "USD") == expected


def test_multiple_calls_with_different_rates():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.side_effect = [
            {"rate": 1.05}, {"rate": 0.85}]

        assert get_exchange_rate_assessment("EUR", "USD") == "fair"
        assert get_exchange_rate_assessment("EUR", "GBP") == "sehr ungünstig"
