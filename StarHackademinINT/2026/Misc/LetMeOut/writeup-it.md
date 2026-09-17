# Let me out

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Misc

<img src="challenge.png">

---

## Soluzione

Appena ci connettiamo al servizio tramite **SSH** e inseriamo la password, veniamo catapultati direttamente all'interno di **Vim**:

<img src="vim.png">

Ci troviamo all'interno di un file chiamato `message.txt`, aperto in modalità sola lettura.

Proviamo inizialmente a uscire premendo Ctrl+C:

<img src="exit_vim.png">

Dopo aver fatto ciò, compare in basso a sinistra un messaggio che ci indica come uscire correttamente dall'editor: è sufficiente digitare :qa e premere Invio.

<img src="flag.png">

Una volta eseguito il comando, torniamo finalmente alla nostra shell.

A questo punto possiamo elencare i file presenti nella directory corrente con `ls` e troviamo un file chiamato `flag.txt`.

Ci basta quindi utilizzare `cat` per leggerne il contenuto e ottenere finalmente la flag.

---

## Flag

```
Star{Wo0aa@4_y0u_Go7_0u7_aNd_v1m_iz_ur_n3_fR1eNd}
```

