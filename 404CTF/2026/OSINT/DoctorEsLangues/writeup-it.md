# Doctor Es Langues

**Competizione:** 404CTF 2026 <br>
**Categoria:** OSINT

<img src="doctoreslangues.png">

---
## Soluzione
### Analisi
Ci viene fornita un’immagine che corrisponde al banner del profilo della persona ricercata. Come prima analisi eseguo il comando file, mi permette di leggere eventuali metadati EXIF incorporati.

<img src="sadi.png">

L’output ci rivela due campi interessanti:
- description
- manufacturer

Entrambi i campi riportano lo stesso valore e indicano chiaramente che l’immagine corrisponde al banner del profilo Twitter di SadiQuatrenot.

### Ricerca del profilo

Utilizzo una dork mirata per trovare il profilo corretto. Su Google non funziona più perché X non è più indicizzato, ma su altri browser sì.

<img src="profileX.png">

Una volta trovato il profilo, noto che nei post compaiono due elementi fondamentali:

- l'immagine del **suo CV**
- il link al **suo blog personale**

<img src="post.png">

### Analisi del blog e del CV
Nel suo blog personale è presente il CV, ma… non compare alcuna lingua con livello “confirmé”.

Tuttavia, scorrendo i post, scopro un dettaglio importante cioè che Sadi ha pubblicato una correzione al suo CV precedente.

<img src="correction.png">

Questo significa che la versione attuale non è quella utile alla challenge.

### Recupero del vecchio CV

Internet non dimentica. Uso la **Wayback Machine** per recuperare la versione precedente del blog

<img src="wayback_machine.png">

Gli snapshot che ci interessano sono del 7 e 8 maggio. La versione del 19 è quella definitiva (non utile), quindi apro lo snapshot dell’8 maggio alle 11:33.

<img src="flag.png">

La lingua con livello “confirmé” è il malese.

---
## Flag
```
404CTF{malais}
```