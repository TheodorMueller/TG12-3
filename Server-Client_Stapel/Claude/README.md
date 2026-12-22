# Stapel und Warteschlange (Client-Server)

## 1 Installation und Inbetriebnahme
Benötigt: Python 3.10 oder neuer, ein aktueller Browser, Flask ab 3.0.

    pip install -r requirements.txt
    python server.py

- Gleicher Rechner: `http://127.0.0.1:12345`
- Anderer Rechner im selben Netz: `http://<IP-des-Servers>:12345`
  (IP mit `ipconfig` bzw. `ip a` ermitteln; Port 12345 ggf. in der Firewall freigeben).
- Port oder maximale Länge ändern: in `server.py` (`app.run`, `MAX_LAENGE`).

## 2 Technische Realisierung
| Datei | Aufgabe |
|---|---|
| datenstrukturen.py | Klassen Knoten, Stapel, Warteschlange |
| server.py | Flask-Server, Prüfung der Eingaben, Fehlerbehandlung |
| templates/WbClient.html | Oberfläche |
| static/JSclient.js | Anfragen senden, Inhalt darstellen |
| static/style.css | Gestaltung |

```mermaid
classDiagram
  Stapel --> "0..1" Knoten : anfang
  Warteschlange --> "0..1" Knoten : kopf, ende
  Knoten --> "0..1" Knoten : naechster
```

Kommunikation über HTTP mit JSON:

| Anfrage | Bedeutung |
|---|---|
| `GET /api/stapel` | Inhalt lesen |
| `POST /api/stapel/push` mit `{"wert": "A"}` | einfügen |
| `POST /api/stapel/pop` | entfernen |

Antwort: `{"inhalt": ["B", "A"], "ergebnis": ...}` oder `{"inhalt": [...], "fehler": "..."}`.
Statuscodes: 200 Erfolg, 400 ungültige Eingabe, 404 unbekannte Operation, 409 Struktur leer.
Ein `Lock` schützt die Daten bei gleichzeitigen Zugriffen. Die Daten liegen nur im
Arbeitsspeicher und sind nach einem Neustart weg. Alle Clients sehen dieselben Daten.

## 3 Bedienung
**Stapel:** `A` eingeben, *push*; dann `B`, *push*. B steht oben.
*top* zeigt `"B"`, ohne es zu entfernen. *pop* gibt `"B"` zurück und entfernt es.

**Warteschlange:** `A` und `B` mit *enqueue* einfügen. A steht links (vorne).
*dequeue* gibt `"A"` zurück.

*ist_leer* liefert `true`/`false`, *anzahl_elemente* die Anzahl, *Neu* leert die Struktur.
Grüne Meldungen sind Rückgabewerte, rote Meldungen sind Fehler.
Andere Clients sehen Änderungen erst nach ihrer nächsten Aktion oder nach Neuladen.
