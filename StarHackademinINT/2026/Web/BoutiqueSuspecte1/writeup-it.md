# Boutique Suspecte 1/2

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Web

<img src="challenge.png">

---

## Soluzione

<img src="millibelle.png">

La challenge ci dice che un **costume segreto** si nasconde all'interno di questo e-commerce e che dovremo acquistarlo per ottenere la flag.

Inizialmente abbiamo a disposizione solamente 1 €, mentre i tre prodotti visibili hanno prezzi decisamente più elevati. La prima cosa che mi è venuta in mente è stata quindi quella di provare a manipolare il prezzo inviato al server durante l'acquisto. Se fossi riuscito ad acquistare i prodotti gratuitamente, avrei potuto verificare se uno di questi nascondesse la flag o se l'acquisto di tutti e tre sbloccasse qualche comportamento particolare.

Per analizzare le richieste HTTP ho utilizzato **Burp Suite**. Mostrerò il test effettuato sul prodotto più costoso, anche se anticipo che questa strada non permetterà di ottenere direttamente la flag.

La richiesta di acquisto contiene infatti due parametri controllabili dal client:

id_produit=3&prix=200000.0

<img src="burpPost.png">

Proviamo quindi a modificare prix, impostandolo a 0.

In questo modo il server accetta comunque la transazione e possiamo acquistare il prodotto senza spendere denaro.

<img src="pay.png">

Tuttavia, l'acquisto non ci restituisce né la flag né un comportamento particolare. Provando la stessa tecnica anche con gli altri due prodotti ottengo lo stesso risultato.

A questo punto mi concentro sulla **barra di ricerca**, che risulta particolarmente interessante.

Normalmente, cercando il nome di un prodotto, il backend potrebbe eseguire una query SQL basata su un LIKE, ad esempio:

```SQL
SELECT * FROM products
WHERE name LIKE '%<q>%';
```

Essendo una challenge classificata come easy, ho quindi ipotizzato che l'input dell'utente non fosse gestito tramite **prepared statement** e che fosse possibile inserire direttamente del codice SQL all'interno del parametro q.

Per verificare questa ipotesi, possiamo innanzitutto inserire un semplice apice:

'

Questo provoca un **500 Internal Server Error**, un comportamento compatibile con un input che sta interferendo con una query SQL.

Basta provare quindi con una SQL injection:

```SQL
' OR 1=1 -- -
```

L'idea è quella di chiudere la stringa SQL con ', aggiungere una condizione sempre vera tramite OR 1=1 e infine commentare il resto della query con --.

Di conseguenza, grazie all'OR, il WHERE risulta vero per tutte le righe, indipendentemente dal risultato del LIKE.

<img src="sql_injection.png">

Ed ecco il risultato. Oltre ai tre prodotti normalmente visibili, compare un quarto prodotto nascosto.

Posso quindi raggiungerlo direttamente tramite: https://boutique-suspecte.challenges.hackademint.org/produit/98715686129

Senza questa SQL injection, trovare l'ID `98715686129` tramite una semplice enumerazione degli endpoint ci avrei perso un'eternità.

Ripetiamo quindi l'acquisto della **Couronne Royale** tramite Burp Suite, modificando eventualmente prix a 0 e inoltrando la richiesta con Forward.

<img src="burp_flag.png">

La transazione va a buon fine e questa volta il server riconosce l'acquisto del prodotto segreto e ci restituisce la flag:

<img src="flag.png">

---

## Flag

```
Star{ca@Rnav@l_r0y@l}
```