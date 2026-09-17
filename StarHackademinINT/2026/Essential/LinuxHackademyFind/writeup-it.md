# Linux Hackademy : Find

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

La challenge ci informa che dobbiamo trovare il file flag.txt con una dimensione di 54 byte. Una volta effettuata la connessione tramite SSH, possiamo iniziare esplorando il contenuto della directory corrente:

<img src="list_folders.png">

Notiamo che nella directory corrente è presente un flag.txt di soli 10 byte. Proviamo a leggerlo con cat, ma il contenuto è composto solamente da caratteri indecifrabili. Inoltre, possiamo osservare la presenza di numerose directory.

Dobbiamo quindi cercare ricorsivamente all'interno delle directory per individuare il flag.txt corretto, ovvero quello di 54 byte.

Un indizio importante ci viene fornito direttamente dal titolo della challenge: find è infatti il comando che ci permette di effettuare questa ricerca in modo ricorsivo.

Possiamo utilizzare il seguente comando:

```bash
find . -type f -size 54c
```

Il comando cerca, a partire dalla directory corrente (.), tutti i file (-type f) con una dimensione esatta di 54 byte (-size 54c).

L'output ci mostra il percorso del flag.txt corretto, che possiamo quindi leggere con cat:

<img src="flag.png">

In questo modo otteniamo finalmente la flag.

---

## Flag

```
Star{F1nD_1z_sUp3r_p0weRful_bU7_1t_isNt_7h3_onLy_w@y}
```
