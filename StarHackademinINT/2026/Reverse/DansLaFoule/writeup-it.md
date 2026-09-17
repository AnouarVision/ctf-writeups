# Dans la foule

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Reverse

<img src="challenge.png">

---

## Soluzione

La challenge ci fornisce un eseguibile **ELF**. Come prima cosa, analizziamo il file per capire che tipo di binario abbiamo davanti:

<img src="recon.png">

Il dettaglio `not stripped` ci piace, perché significa che il binario conserva ancora i simboli, rendendo l'analisi più semplice.

A questo punto, prima di procedere con un'analisi più approfondita del codice, possiamo verificare se nel binario sono presenti stringhe leggibili. Utilizziamo quindi **strings** e cerchiamo direttamente quelle contenenti Star:

<img src="flag.png">

---

## Flag

```
Star{P4sTr3sB13nCach3}
```