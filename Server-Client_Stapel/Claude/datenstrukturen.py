"""Stapel und Warteschlange als selbst verkettete Knoten."""


class Knoten:
    def __init__(self, inhalt: str, naechster: "Knoten | None" = None):
        self.inhalt = inhalt        # gespeicherter String
        self.naechster = naechster  # Verweis auf den Nachfolger (Assoziation)


class Stapel:
    """LIFO: Was zuletzt kommt, geht zuerst."""

    def __init__(self):
        self.anfang: Knoten | None = None  # oberstes Element
        self.hoehe = 0                     # Anzahl der Elemente

    def push(self, daten: str) -> None:
        self.anfang = Knoten(daten, self.anfang)  # neuer Knoten zeigt auf den alten Anfang
        self.hoehe += 1

    def pop(self) -> str:
        inhalt = self.top()                  # löst bei leerem Stapel den Fehler aus
        self.anfang = self.anfang.naechster  # obersten Knoten aushängen
        self.hoehe -= 1
        return inhalt

    def top(self) -> str:
        if self.anfang is None:
            raise IndexError("Der Stapel ist leer.")
        return self.anfang.inhalt            # nur lesen, nichts entfernen

    def ist_leer(self) -> bool:
        return self.anfang is None

    def anzahl_elemente(self) -> int:
        return self.hoehe                    # Zähler, kein Durchlaufen nötig

    def inhalte(self) -> list[str]:
        """Hilfsoperation: alle Inhalte von oben nach unten (nur zur Übertragung)."""
        liste, knoten = [], self.anfang
        while knoten is not None:
            liste.append(knoten.inhalt)
            knoten = knoten.naechster
        return liste


class Warteschlange:
    """FIFO: Was zuerst kommt, geht zuerst."""

    def __init__(self):
        self.kopf: Knoten | None = None  # vorderstes Element
        self.ende: Knoten | None = None  # hinterstes Element
        self.hoehe = 0

    def enqueue(self, daten: str) -> None:
        neu = Knoten(daten)              # Nachfolger ist None, da ganz hinten
        if self.kopf is None:
            self.kopf = neu              # erstes Element ist zugleich Kopf
        else:
            self.ende.naechster = neu    # hinten anhängen
        self.ende = neu

        # Zähler in beiden Fällen erhöhen
        self.hoehe += 1

    def dequeue(self) -> str:
        if self.kopf is None:
            raise IndexError("Die Warteschlange ist leer.")
        inhalt = self.kopf.inhalt
        self.kopf = self.kopf.naechster  # zweites Element rückt vor
        if self.kopf is None:
            self.ende = None             # Schlange ist jetzt leer
        self.hoehe -= 1
        return inhalt

    def ist_leer(self) -> bool:
        return self.kopf is None

    def anzahl_elemente(self) -> int:
        return self.hoehe

    def inhalte(self) -> list[str]:
        """Hilfsoperation: alle Inhalte von vorne nach hinten."""
        liste, knoten = [], self.kopf
        while knoten is not None:
            liste.append(knoten.inhalt)
            knoten = knoten.naechster
        return liste
