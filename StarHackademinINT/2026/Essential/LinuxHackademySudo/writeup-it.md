# Vous N'avez Pas Les Bases

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

La challenge ci informa che l'utente sudoku possiede la flag e che ci ha delegato i permessi necessari per recuperarlo.

Siamo però connessi come **suuuudoo**, quindi controlliamo quali privilegi ci sono stati concessi tramite **sudo**:

<img src="sudo.png">

<img src="privilege.png">

attraverso man sudo vediamo che la ```option -l``` serve a elencare i comandi che l'utente corrente è autorizzato a eseguire tramite sudo.

Questo significa che suuuudoo può eseguire qualsiasi comando come l'utente sudoku.

<img src="option_u.png">

Possiamo quindi utilizzare ```sudo -u sudoku``` per visualizzare il contenuto della sua home. Tra i file troviamo flag.txt. Possiamo quindi leggerlo direttamente:

<img src="flag.png">

---

## Flag

```
Star{SUd0_1z_n07_@lOn3_th3rE_1z_@lz0_rUn0_4nd_d0aS}
```