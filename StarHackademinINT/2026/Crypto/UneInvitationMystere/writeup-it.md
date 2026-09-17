# Une invitation mystère

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

La challenge ci fornisce già un indizio importante: **Cesare**. Dobbiamo quindi applicare un **cifrario di Cesare** e trovare lo shift corretto che permetta di trasformare la stringa cifrata:

```
Vwdu{Yhqlvh}
```

nel formato previsto, ovvero iniziando con Star. Per effettuare la decodifica possiamo utilizzare **CyberChef**. Inseriamo la stringa cifrata e utilizziamo l'operazione ROT13 che in realtà è uno generico, impostando i parametri in modo da ruotare sia le lettere maiuscole che quelle minuscole.

<img src="flag.png">

Dopo aver provato diversi valori, lo shift corretto è 23.

---

## Flag
```
Star{Venise}
```