# Baby Shark

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

Ci viene fornito un file di cattura (chall.pcap), osserviamo da Wireshark che in TCP viene instaurata una connessione tra due host principali: **10.89.1.47** (porta 41306) e **10.89.1.48** (porta 67).

Analizzando la sessione TCP completa tramite la funzione **Follow -> TCP Stream** di Wireshark, otteniamo per ogni stream il seguente scambio di messaggi:

```text
[10.89.1.47:41306 -> 10.89.1.48:67]
Hi Baby shark! Are you enjoying the carnival ?

[10.89.1.48:67 -> 10.89.1.47:41306]
Hi Friend ! I am very much enjoying it! What's your favorite activity ?

[10.89.1.47:41306 -> 10.89.1.48:67]
I like putting masks on, and you ?

[10.89.1.48:67 -> 10.89.1.47:41306]
That's so cool ! I prefer decoding base 64 tho

[10.89.1.47:41306 -> 10.89.1.48:67]
That's awesome !! Can you try this ? VGhlIGZsYWcgaXMgdGhlIHRpbWUgb2YgdGhpcyBzZXF1ZW5jZQ==

[10.89.1.47:41306 -> 10.89.1.48:67]
Yes the answer is----
```

Decodificando il messaggio in Base64, ottengo questo messaggio:

<img src="secret_message.png">

Il pacchetto 42 è quello che ci interessa, il timestamp (il tempo trascorso dall'inizio della registrazione della cattura) è:

<img src="flag.png">

---

## Flag

```
Star{19.611834}
```