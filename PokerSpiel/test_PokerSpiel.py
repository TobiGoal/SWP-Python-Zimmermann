from PokerSpiel import getRandom, checkSameCard, checkStraight

def test_getRandom():
    # Testet, ob die Funktion getRandom() eine Liste von 5 Karten zurückgibt
    gezogeneKarten = getRandom()
    assert isinstance(gezogeneKarten, list), "getRandom() sollte eine Liste zurückgeben"
    assert len(gezogeneKarten) == 5, "getRandom() sollte genau 5 Karten zurückgeben"
    for karte in gezogeneKarten:
        assert isinstance(karte, int), "Jede gezogene Karte sollte ein Integer sein"

def test_checkSameCard():
    # Testet, ob die Funktion checkSameCard() korrekt funktioniert
    gezogeneKarten = [13, 26, 18, 51, 3]
    assert checkSameCard(gezogeneKarten, 2, 13) == True, "checkSameCard() sollte True zurückgeben"
    assert checkSameCard(gezogeneKarten, 3, 13) == False, "checkSameCard() sollte False zurückgeben"

def test_checkStraight():
    # Testet, ob die Funktion checkStraight() korrekt funktioniert
    gezogeneKarten = [1, 2, 3, 4, 13]
    assert checkStraight(gezogeneKarten, 13) == True, "checkStraight()1 sollte True zurückgeben"
    
    gezogeneKarten = [8, 22, 36, 24, 38]
    assert checkStraight(gezogeneKarten, 13) == True, "checkStraight()2 sollte True zurückgeben"
    
    gezogeneKarten = [2, 3, 5, 6, 7]
    assert checkStraight(gezogeneKarten, 13) == False, "checkStraight() sollte False zurückgeben"