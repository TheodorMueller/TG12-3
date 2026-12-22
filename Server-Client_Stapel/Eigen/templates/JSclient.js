document.getElementById("Warteschlange-Daten").addEventListener("submit-Warteschlange", async function(event) {
    event.preventDefault(); // Seite soll nicht neu geladen werden


    const spieler = {
        anf: document.getElementById("anf").value,
        weg: parseInt(document.getElementById("weg").value)        
    };


    // Daten an den Server senden
    const response = await fetch("https://legendary-fishstick-pjp75w6q76gwh7r4g-12345.app.github.dev/",{
       method: "POST",
       headers: {
        "Content-Type": "application/json"
       },
       body: JSON.stringify(spieler)
    });

    // Antwort anzeigen
    const ergebnis = await response.json();
    document.getElementById("serverAntwort-Warteschlange").textContent = JSON.stringify(ergebnis, null, 2)

});

document.getElementById("Stack-Daten").addEventListener("submit-Stack", async function(event) {
    event.preventDefault(); // Seite soll nicht neu geladen werden


    const spieler = {
        push: document.getElementById("push").value,
        pop: parseInt(document.getElementById("pop").value)
    };




    // Daten an den Server senden
    const response = await fetch("https://legendary-fishstick-pjp75w6q76gwh7r4g-12345.app.github.dev/",{
       method: "POST",
       headers: {
        "Content-Type": "application/json"
       },
       body: JSON.stringify(spieler)
    });

    // Antwort anzeigen
    const ergebnis = await response.json();
    document.getElementById("serverAntwort-Stack").textContent = JSON.stringify(ergebnis, null, 2)

});