from threading import Lock

from flask import Flask, jsonify, render_template, request

from datenstrukturen import Stapel, Warteschlange

MAX_LAENGE = 100  # längster erlaubter String

app = Flask(__name__)
daten = {"stapel": Stapel(), "warteschlange": Warteschlange()}  # Speicher auf dem Server
klassen = {"stapel": Stapel, "warteschlange": Warteschlange}
sperre = Lock()  # verhindert, dass zwei Clients gleichzeitig ändern

# erlaubte Operationen je Struktur (Whitelist)
OPERATIONEN = {
    "stapel": {"neu", "push", "pop", "top", "ist_leer", "anzahl_elemente"},
    "warteschlange": {"neu", "enqueue", "dequeue", "ist_leer", "anzahl_elemente"},
}


def antwort(name, code=200, **felder):
    """Jede Antwort enthält den vollständigen aktuellen Inhalt."""
    return jsonify(inhalt=daten[name].inhalte(), **felder), code


@app.route("/")
def startseite():
    return render_template("WbClient.html")


@app.get("/api/<name>")
def status(name):
    if name not in daten:
        return jsonify(fehler="Unbekannte Datenstruktur."), 404
    with sperre:
        return antwort(name)


@app.post("/api/<name>/<operation>")
def ausfuehren(name, operation):
    if operation not in OPERATIONEN.get(name, set()):
        return jsonify(fehler="Unbekannte Operation."), 404

    with sperre:
        if operation == "neu":
            daten[name] = klassen[name]()  # neue, leere Struktur erzeugen
            return antwort(name, ergebnis="neu erzeugt")

        methode = getattr(daten[name], operation)  # z. B. daten["stapel"].push

        if operation in ("push", "enqueue"):
            anfrage = request.get_json(silent=True)  # None bei ungültigem JSON
            wert = anfrage.get("wert") if isinstance(anfrage, dict) else None
            if not isinstance(wert, str) or not wert.strip() or len(wert) > MAX_LAENGE:
                return antwort(name, 400, fehler=f"Bitte 1 bis {MAX_LAENGE} Zeichen eingeben.")
            methode(wert)
            return antwort(name, ergebnis="kein Rückgabewert")

        try:
            return antwort(name, ergebnis=methode())  # pop, top, dequeue, ...
        except IndexError as fehler:                  # Zugriff auf leere Struktur
            return antwort(name, 409, fehler=str(fehler))


if __name__ == "__main__":
    # 0.0.0.0 = auch von anderen Rechnern erreichbar; debug bleibt aus (Sicherheit)
    app.run(host="0.0.0.0", port=12345, debug=False)
