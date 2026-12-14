# BNFT, TMMH

# TODO: Implementiere den String Calculator mit TDD
# Hinweise: Beginne mit den Basisregeln ("" -> 0, "1" -> 1, "1,2" -> 3)
# Erweitere schrittweise mit Tests für \n, benutzerdefinierte Delimiter, etc.


def add(numbers: str, delimiter: str = ",") -> int:
    if numbers == "":
        return 0

    # Neuzeile soll immer als trenner gewertet werden
    parts = numbers.replace("\n", delimiter).split(delimiter)

    result = 0
    negative = []

    for part in parts:
        num = int(part)
        if num < 0:
            negative.append(num)
        elif num <= 1000:
            result += num

    if negative:
        raise ValueError(f"Negative Zahlen nicht erlaubt: {negative}")

    return result
