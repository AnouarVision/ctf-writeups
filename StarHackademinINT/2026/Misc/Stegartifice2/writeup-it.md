# Stegartifice 2/3

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Misc

<img src="challenge.png">

---

## Soluzione

In allegato viene fornita un'immagine raffigurante un fuoco d'artificio.

La prima cosa che faccio è effettuare una breve fase di analisi:

<img src="analysis.png">

Non noto nulla di particolare. Controllando inoltre i diversi canali dell'immagine tramite [StegOnline](https://www.georgeom.net/StegOnline/upload) non emerge nulla.

Provo anche con `strings` ma non trovo stringhe particolari. A questo punto non ho ancora elementi sufficienti per proseguire con l'analisi.

Dopo averci riflettuto, noto però un dettaglio insolito nel testo della challenge. Viene specificato che il fuoco d'artificio appartiene a **Bretagne Pyro**, osservabile durante il Carnevale e soprattutto viene detto:

> j'ai l'impression qu'il a réalisé des toutes petites modifications **par rapport aux images que d'autres gens auraient pu prendre**

Significa che l'immagine potrebbe essere stata modificata rispetto a una fotografia originale scattata da altre persone.

Decido quindi di cercare l'immagine originale utilizzando **Google Lens**:

<img src="bretagne_pyro.png">

La ricerca restituisce immediatamente l'immagine corrispondente. La scarico e la confronto con quella fornita dalla challenge.

Per confrontare le due immagini utilizzo `compare`, uno strumento della suite **ImageMagick**, la cui documentazione è disponibile in questo link: https://imagemagick.org/compare/.

Confronta due immagini **pixel per pixel** e genera un'immagine che evidenzia le differenze tra loro.

Aprendo flag.png avrò la flag:

<img src="flag.png">

---

## Flag

```
Start{Galloudus_eo_XOR}
```