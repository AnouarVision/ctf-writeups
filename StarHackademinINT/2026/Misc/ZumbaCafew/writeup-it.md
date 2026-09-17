# Zumba;Cafew

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Misc

<img src="challenge.png">

---

## Soluzione

La challenge ci informa che, durante il carnevale, stiamo ascoltando una musica le cui parole sembrano prive di senso ma che contiene un messaggio nascosto.

Direi che un indizio importante è proprio il riferimento alla musica e al fatto che dal secondo quindici in poi cambia qualcosa nel suono. Questo, insieme al tema **"messaggio nascosto"** suggerisce di analizzare lo **spettro delle frequenze** tramite uno **spettrogramma**.

Per farlo ho utilizzato **Audio Spectrum Analyzer** ([spectrum.utils.com](https://spectrum.utils.com/)), caricando il file wav.

<img src="flag.png">

Impostando però la visualizzazione su scala lineare, anziché logaritmica, il messaggio nascosto diventa chiaramente visibile.

---

## Flag

```
Star{Bande_Désorganisée}
```