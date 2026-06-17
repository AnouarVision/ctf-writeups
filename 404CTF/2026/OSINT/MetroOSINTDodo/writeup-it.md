# Metro OSINT Dodo

**Competizione:** 404CTF 2026 <br>
**Categoria:** OSINT

<img src="metroOSINTDodo.png">

---

## Soluzione

### Non risolto per una sciocchezza

Premessa doverosa: non sono riuscito a chiudere questa challenge per un dettaglio stupido. Fornisco comunque la soluzione completa, incluso il punto in cui mi sono bloccato.

La prima cosa che ho fatto è stata navigare su https://www.bonjour-ratp.fr/, il sito che raccoglie informazioni sulla rete dei trasporti parigini. L'obiettivo era trovare quali linee passano per Châtelet.

<img src="stations_metro.png">

Le linee utili risultano essere la 1, 4, 7, 11 e 14. La 11 si può scartare subito, Châtelet non è una fermata intermedia su quella tratta.

<img src="ligne.png">

Per ciascuna delle linee rimanenti ho confrontato le mappe cercando fermate con nomi o cognomi legati a scienziati, che abbiano Châtelet come fermata intermedia e un tempo di percorrenza di 11-12 minuti.

<img src="ligne1.png">
<img src="ligne4.png">
<img src="ligne7.png">
<img src="ligne14.png">

Ho provato diverse combinazioni, ma nessuna tornava. Ad esempio, Réaumur-Sébastopol → Raspail sulla linea 4:

<img src="reaumur-raspail.png">

14 minuti, troppi. Altre le ho scartate ancora prima perché chiaramente fuori range. Jussieu → Cadet (linea 7) fa 14 minuti. Jussieu → Pierre-et-Marie-Curie invece fa 12:

<img src="jussieu_pierre.png">

...ma non passa per Châtelet, quindi non soddisfa la condizione.

A quel punto mi sono bloccato e ho lasciato perdere.

Solo dopo la fine della challenge, guardando le writeup degli altri partecipanti, ho scoperto che **Réaumur-Sébastopol → Montparnasse-Bienvenüe** fa esattamente 12 minuti e passa per Châtelet. L'avevo scartata perché "Bienvenüe" è il cognome di un ingegnere, non di uno scienziato.

<img src="reaumur-montparnasse.png">

Un ingegnere non è uno scienziato: lui non scopre le leggi dell’universo… le aggira per far stare in piedi i ponti.

---

## Flag

```
404CTF{reaumur-sebastopol_montparnasse-bienvenue}
```