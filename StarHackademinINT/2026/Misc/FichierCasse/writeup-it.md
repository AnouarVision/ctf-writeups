# Fichier Cassé

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Misc

<img src="challenge.png">

---

## Soluzione

Ci viene fornito un file `.docx`. Su **Windows**, aprendolo con **Word**, il programma probabilmente effettua automaticamente una riparazione del documento, riuscendo comunque a mostrarne il contenuto. Su **Linux** invece il file non viene aperto correttamente e viene segnalato come corrotto.

Sapendo però che un file .docx è fondamentalmente un **archivio ZIP** contenente diversi file XML, posso ignorare il problema di apertura e procedere direttamente all'estrazione del suo contenuto.

Una volta estratto l'archivio, controllo direttamente `word/document.xml`, dove posso osservare direttamente il contenuto del documento:

<img src="flag.png">

Ecco la flag

---

## Flag

```
Star{Br0k3n_F1l35_C4n_L34k_1nf0}
```
