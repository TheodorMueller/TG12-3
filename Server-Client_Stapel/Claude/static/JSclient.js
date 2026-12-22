// Ein gemeinsamer Code für beide Bereiche (keine doppelten Funktionen)
async function senden(bereich, operation) {
  const name = bereich.dataset.name;
  const eingabe = bereich.querySelector("input");
  const meldung = bereich.querySelector(".meldung");

  // ohne Operation: nur Inhalt lesen (GET); sonst Operation ausführen (POST)
  let url = `/api/${name}`;           // relativ: funktioniert mit jeder Server-IP
  const optionen = {};
  if (operation) {
    url += `/${operation}`;
    optionen.method = "POST";
    optionen.headers = { "Content-Type": "application/json" };
    optionen.body = JSON.stringify({ wert: eingabe.value });
  }

  try {
    const antwort = await fetch(url, optionen);
    const json = await antwort.json();

    if (json.inhalt) zeichnen(bereich, json.inhalt);

    meldung.classList.toggle("fehler", !antwort.ok);
    if (!antwort.ok) {
      meldung.textContent = json.fehler;
    } else if (operation) {
      meldung.textContent = `${operation}: ${JSON.stringify(json.ergebnis)}`;
      if (operation === "push" || operation === "enqueue") eingabe.value = "";
    }
  } catch (e) {                        // Server aus, Netzwerk weg, keine JSON-Antwort
    meldung.classList.add("fehler");
    meldung.textContent = "Keine Verbindung zum Server. Läuft er noch?";
  }
}

function zeichnen(bereich, inhalt) {
  const liste = bereich.querySelector(".inhalt");
  liste.replaceChildren();             // alte Anzeige löschen
  for (const text of inhalt) {
    const li = document.createElement("li");
    li.textContent = text;             // textContent: Eingaben werden nie als HTML ausgeführt
    liste.appendChild(li);
  }
  if (inhalt.length === 0) liste.textContent = "(leer)";
}

for (const bereich of document.querySelectorAll("section")) {
  bereich.querySelector("form").addEventListener("submit", (event) => {
    event.preventDefault();            // Seite nicht neu laden
    senden(bereich, event.submitter?.dataset.op ?? bereich.querySelector("form button").dataset.op);
  });
  bereich.querySelectorAll("button[data-op]").forEach((knopf) => {
    if (!knopf.closest("form")) knopf.addEventListener("click", () => senden(bereich, knopf.dataset.op));
  });
  senden(bereich);                     // Inhalt beim Laden anzeigen
}
