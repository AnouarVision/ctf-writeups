# Stegartifice 1/3

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Misc

<img src="challenge.png">

---

## Soluzione

La challenge ci fornisce un file PNG. Trattandosi di una challenge di **steganografia**, una delle prime analisi che possiamo effettuare è l'ispezione dei **bit plane** dell'immagine, ovvero dei singoli piani di bit che compongono i pixel.

Per farlo possiamo utilizzare **[StegOnline](https://georgeom.net/StegOnline/upload)**. Carichiamo quindi l'immagine su StegOnline e controlliamo la sezione Bitplanes.

Analizzando i diversi piani di bit:

<img src="flag.png">

Trovata. In questo caso, la flag è stata nascosta nei bit meno significativi (LSB) del canale rosso dell'immagine.

---

## Flag

```
Star{Les_Splendides_Bombes}
```