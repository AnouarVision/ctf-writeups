# Mais elle fuit(e) les caméras

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Misc

<img src="challenge.png">

---

## Soluzione

<img src="cameras.png">

Nel PDF sono presenti due catture effettuate dalla telecamera **C17-Bat U4 RDC**. Già dal riferimento a **MAISEL** ho intuito che la telecamera si trovasse in uno dei padiglioni residenziali della struttura, contrassegnati da sigle come U1, U2, U3, U4 e U5.

Ci interessa ai fini della challenge? No. Era pura curiosità.

Osservando il PDF a prima vista, notiamo che quasi metà del corpo della persona è stata coperta da una grossa emoji sorridente. Ho pensato da lì che l'errore fosse proprio nel modo in cui era stata inserita, probabilmente si trattava di un layer sovrapposto all'immagine, anziché essere stato integrato direttamente in essa.

Per verificare questa ipotesi ho utilizzato **Files Editor** (https://files-editor.com/it). Dopo aver caricato il PDF e selezionato **Modifica PDF**, si può cliccare sull'emoji e trascinarla, poiché viene riconosciuta come un oggetto separato all'interno del documento.

Spostando l'emoji, possiamo quindi visualizzare la parte dell'immagine che era stata nascosta.

<img src="flag.png">

E sì, a quanto pare ci troviamo davanti a una bella ragazza. Complimenti anche per la scelta del vestito.

---

## Flag

```
Star{You_l053}
```

