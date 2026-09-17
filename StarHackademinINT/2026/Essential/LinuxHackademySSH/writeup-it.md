# Linux Hackademy: SSH

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

Questa è una delle challenge introduttive al protocollo SSH e ai principali comandi Linux. L'obiettivo è connettersi al server remoto e leggere il file contenente la flag.

La challenge ci fornisce tutte le informazioni necessarie per effettuare la connessione: **hostname**, **porta**, **username** e **password**.

Per connetterci utilizziamo il comando:

```bash
ssh username@hostname -p port
```

L'opzione **-p** ci permette di specificare una porta diversa da quella predefinita di SSH, che ricordo essere la 22.

Una volta effettuato l'accesso al server, possiamo visualizzare il contenuto della directory corrente con il comando ls.

Troviamo quindi il file flag.txt. Utilizziamo **cat** per visualizzarne il contenuto.


<img src="kittycat.png">

---

## Flag

```
Star{1sn7_mY_c@t_k@wA1ii1???}
```

