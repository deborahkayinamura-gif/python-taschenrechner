# Taschenrechner - Deborah Ingabire Kayinamura
# Erstes Python-Projekt | 2026

def addieren(a, b):
    return a + b

def subtrahieren(a, b):
    return a - b

def multiplizieren(a, b):
    return a * b

def dividieren(a, b):
    if b == 0:
        return "Fehler: Division durch Null ist nicht möglich."
    return a / b

def taschenrechner():
    print("=" * 40)
    print("     Willkommen beim Taschenrechner!")
    print("=" * 40)

    while True:
        print("\nBitte wähle eine Rechenart:")
        print("  1 → Addition (+)")
        print("  2 → Subtraktion (-)")
        print("  3 → Multiplikation (*)")
        print("  4 → Division (/)")
        print("  5 → Beenden")

        auswahl = input("\nDeine Wahl (1-5): ")

        if auswahl == "5":
            print("\nAuf Wiedersehen!")
            break

        if auswahl not in ["1", "2", "3", "4"]:
            print("Ungültige Eingabe. Bitte 1 bis 5 eingeben.")
            continue

        try:
            zahl1 = float(input("Erste Zahl: "))
            zahl2 = float(input("Zweite Zahl: "))
        except ValueError:
            print("Fehler: Bitte nur Zahlen eingeben.")
            continue

        if auswahl == "1":
            ergebnis = addieren(zahl1, zahl2)
            zeichen = "+"
        elif auswahl == "2":
            ergebnis = subtrahieren(zahl1, zahl2)
            zeichen = "-"
        elif auswahl == "3":
            ergebnis = multiplizieren(zahl1, zahl2)
            zeichen = "*"
        elif auswahl == "4":
            ergebnis = dividieren(zahl1, zahl2)
            zeichen = "/"

        print(f"\n➤ Ergebnis: {zahl1} {zeichen} {zahl2} = {ergebnis}")

# Programm starten
taschenrechner()

