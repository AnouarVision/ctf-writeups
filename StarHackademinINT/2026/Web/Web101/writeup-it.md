# Web 101

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Web

<img src="challenge.png">

---

## Soluzione

<img src="web101.png">

La challenge ci informa che è stato preparato un sito in grado di fornire la flag esclusivamente agli **organizzatori del carnevale**.

Analizzando il file `main.js`, possiamo ricostruire la logica utilizzata dalla pagina:

```Javascript
document.getElementById("button").addEventListener("click", handleClick);


async function handleClick(){
    try {
        let pseudo = document.getElementById("input").value;
        if (pseudo === "organisateur"){
            document.getElementById("message").innerText = "Pas le droit de se faire passer pour un organisateur !!!"
            return
        }
        const r = await fetch("/api/", {
            method: "POST",
            body: JSON.stringify({"pseudo": pseudo}),
            headers: {
                "pseudo": pseudo,
                "Content-Type": "application/json"
            }
        })
        const js = await r.json()
        document.getElementById("message").innerText = js["reponse"];
    }
    catch {
        document.getElementById("message").innerText = "Pas le droit de modifier la page !"
    }
}
```

Ho notato subito un controllo interessante:

```Javascript
if (pseudo === "organisateur"){
    document.getElementById("message").innerText = "Pas le droit de se faire passer pour un organisateur !!!"
    return
}
```

Se inseriamo `organisateur` nel campo di input e inviamo il form, il JavaScript blocca la richiesta e mostra il messaggio.

Si tratta però di un controllo esclusivamente **lato client**. Come visto in un'altra challenge web, non possiamo considerarlo un vero meccanismo di sicurezza, poiché il codice JavaScript viene eseguito sul nostro browser e può essere facilmente aggirato.

Possiamo quindi ignorare completamente il controllo del frontend e inviare direttamente la richiesta `POST` all'endpoint `/api/` utilizzando `curl`:

<img src="flag.png">

Ottimo, il server risponde fornendoci la flag.

---

## Flag

```
Star{m4St3r_0f_SSRF}
```