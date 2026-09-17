# Histogit

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Osint

<img src="challenge.png">

---

## Soluzione

Il classico errore del fare il push del `.env` senza aver configurato correttamente il `.gitignore`.

Per prima cosa cerco il nome utente del creatore della challenge:

<img src="search.png">

Trovo una sua repository collegata al suo README personale. Entrando nel profilo noto che ha solamente due repository:

<img src="repositories.png">

Controllando la repository, non trovo alcun .env quindi probabilmente si è ricordato del `.gitignore` solo in un secondo momento.

A questo punto vado direttamente a controllare la cronologia dei commit. Ed è proprio lì che trovo la flag:

<img src="flag.png">

---

## Flag

```
Star{F0UIIEZ_D@N5_L0G5}
```