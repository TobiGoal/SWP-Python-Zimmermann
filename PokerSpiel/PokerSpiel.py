import random

#Führt die Pokersimulation durch und gibt die statistik zurück
def pokersimulation(anzahl : int, farb_anzahl : int) -> dict[str, int]:
    ergebnisse = {
        "Royal Flush": 0,
        "Straight Flush": 0,
        "Vierling": 0,
        "Full House": 0,
        "Flush": 0,
        "Straight": 0,
        "Drilling": 0,
        "Two Pair": 0,
        "Pair": 0,
        "High Card": 0
    }

    for i in range(anzahl):
        gezogeneKarten = getRandom()
        if checkRoyalFlush(gezogeneKarten, farb_anzahl):
            hand = "Royal Flush"
        elif checkStraightFlush(gezogeneKarten, farb_anzahl):
            hand = "Straight Flush"
        elif checkSameCard(gezogeneKarten, 4, farb_anzahl):
            hand = "Vierling"
        elif checkFullHouse(gezogeneKarten, farb_anzahl):
            hand = "Full House"
        elif checkFlush(gezogeneKarten, farb_anzahl):
            hand = "Flush"
        elif checkStraight(gezogeneKarten, farb_anzahl):
            hand = "Straight"
        elif checkSameCard(gezogeneKarten, 3, farb_anzahl):
            hand = "Drilling"
        elif checkTwoPair(gezogeneKarten, farb_anzahl):
            hand = "Two Pair"
        elif checkSameCard(gezogeneKarten, 2, farb_anzahl):
            hand = "Pair"
        else:
            hand = "High Card"

        ergebnisse[hand] += 1

    return ergebnisse

#Checkt ob in der Hand eine Royal Flush vorhanden ist
def checkRoyalFlush(gezogeneKarten : list[int], farb_anzahl : int) -> bool:
    if checkFlush(gezogeneKarten, farb_anzahl) is False:
        return False
    if checkStraight(gezogeneKarten, farb_anzahl) is False:
        return False
    checkAssUKing = []
    for karten in gezogeneKarten:
        x = karten%farb_anzahl
        if x == farb_anzahl - 1 or x == farb_anzahl - 2:
            checkAssUKing.append(x)
    if farb_anzahl - 1 in checkAssUKing and farb_anzahl - 2 in checkAssUKing:
        return True
    return False

#Checkt ob in der Hand eine Straight Flush vorhanden ist
def checkStraightFlush(gezogeneKarten : list[int], farb_anzahl : int) -> bool:
    if checkFlush(gezogeneKarten, farb_anzahl) is False:
        return False
    if checkStraight(gezogeneKarten, farb_anzahl) is False:
        return False
    return True

#Checkt ob in der Hand eine Flush vorhanden ist
def checkFlush(gezogeneKarten : list[int], farb_anzahl : int) -> bool:
    farben = []
    
    for i in gezogeneKarten:
        x = i // farb_anzahl
        farben.append(x)
    for farbe in farben:
        if farben[0] != farbe:
            return False
    return True

#Checkt ob in der Hand eine Straight vorhanden ist
def checkStraight(gezogeneKarten : list[int], farb_anzahl : int) -> bool:
    zahl = []
    for i in gezogeneKarten:
        x = i%farb_anzahl
        zahl.append(x)
    zahl.sort()

    if zahl == [0, 1, 2, 3, 5]:
        return True

    for i in range(4):
        if zahl[i] + 1 != zahl[i + 1]:
            return False

    return True

#Gibt 5 gezogene Karten zurück, die zufällig aus einem Kartendeck gezogen wurden
def getRandom() -> list[int]:
    karten = list(range(1,52))
    gezogene_karte = []

    for i in range(5):
        laenge = len(karten)
        idx = random.randint(0, laenge - i -1)
        zahl = karten[idx]
        letzterIndex = laenge - i -1

        karten[idx],karten[letzterIndex] = karten[letzterIndex],karten[idx]
        gezogene_karte.append(zahl)

    return gezogene_karte

#Checkt ob in der Hand eine bestimmte Anzahl an gleichen Karten vorhanden ist
def checkSameCard(gezogeneKarten : list[int], Anzahl : int, farb_anzahl : int) -> bool:
    numbers = [karte % farb_anzahl for karte in gezogeneKarten]
    return any(numbers.count(number) == Anzahl for number in numbers)

#Checkt ob in der Hand ein Full House vorhanden ist
def checkFullHouse(gezogeneKarten : list[int], farb_anzahl : int) -> bool:
    return checkSameCard(gezogeneKarten, 3, farb_anzahl) and checkSameCard(gezogeneKarten, 2, farb_anzahl)

#Checkt ob in der Hand zwei Paare vorhanden sind
def checkTwoPair(gezogeneKarten : list[int], farb_anzahl : int) -> bool:
    zahlen = [karte % farb_anzahl for karte in gezogeneKarten]
    paare = sum(zahlen.count(zahl) == 2 for zahl in set(zahlen))
    return paare == 2

def statistik(ergebnisse : dict, wahrscheinlichkeiten : dict, anzahl : int, maxAbstand : float):
    for hand, count in ergebnisse.items():
        simuliert = (count / anzahl) * 100
        theoretisch = wahrscheinlichkeiten[hand]
        differenz = simuliert - theoretisch
        realistisch = ("Nicht Plausible", "Plausible")[abs(differenz) < maxAbstand]
        print(
            f"{hand}: {count} | simuliert: {simuliert:.2f}%"
            f" | theoretisch: {theoretisch:.2f}%"
            f" | Differenz: {differenz:+.2f} Prozentpunkte"
            f" | Realistisch: {realistisch}"
        )

def main():
    anzahl = int(input("Geben Sie die Anzahl der Simulationen ein: "))
    farb_anzahl = 13
    maxAbstand = 0.5
    wahrscheinlichkeiten = {
        "Royal Flush": 0.000154,
        "Straight Flush": 0.00139,
        "Vierling": 0.02401,
        "Full House": 0.1441,
        "Flush": 0.1965,
        "Straight": 0.3925,
        "Drilling": 2.1128,
        "Two Pair": 4.7539,
        "Pair": 42.2569,
        "High Card": 50.1177,
    }
    ergebnisse = pokersimulation(anzahl, farb_anzahl)
    statistik(ergebnisse, wahrscheinlichkeiten, anzahl, maxAbstand)
    #for hand, count in ergebnisse.items():
        #prozent = (count / anzahl) * 100
        #print(f"{hand}: {count} ({prozent:.2f}%)")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Ein Fehler ist aufgetreten: {e}")