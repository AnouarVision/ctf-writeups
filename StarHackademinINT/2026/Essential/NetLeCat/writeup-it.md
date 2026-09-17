# Net Le Cat

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

La challenge richiede di interagire con un servizio remoto e ci viene fornito un template iniziale basato su **pwntools**.

Collegandoci manualmente al servizio tramite **nc**:

<img src="intro_nc.png">

il servizio ci chiede di inviare, uno per riga, i **primi 30 numeri della sequenza di Fibonacci**.

Calcolarli e inserirli manualmente non è conveniente, quindi è possibile automatizzare l'interazione utilizzando pwntools. Nella documentazione delle `tubes` si trovano i metodi utili per ricevere e inviare dati al servizio: https://docs.pwntools.com/en/latest/tubes.html.

Attraverso questo script, non faccio altro che collegarmi al server, inviare OK e generare automaticamente i 30 numeri di Fibonacci, convertendoli da stringhe a bytes tramite `encode()` prima di inviarli, poiché i dati inviati tramite pwntools sono gestiti come sequenze di byte.

```py
from pwn import *

conn = remote('challenges.hackademint.org', 30000)

conn.recvuntil(b"Saisissez OK pour continuer >")
conn.sendline(b"OK")

conn.recvuntil(b"Envoie-les un par ligne")

f0 = 0
f1 = 1

conn.sendline(str(f0).encode())
conn.sendline(str(f1).encode())

for i in range(2, 30):
    fn = f0 + f1
    conn.sendline(str(fn).encode())
    f0 = f1
    f1 = fn

conn.interactive()
```

L'output mostra però che, dopo aver verificato la sequenza, il server ci fornisce un ulteriore numero che bisogna reinviare:

<img src="last_test.png">

Sarebbe stato facile se fosse finito così. Per quanto riguarda il numero, il problema è che **il suo valore è dinamico e viene generato dal servizio**.

Quindi bisogna leggerlo dalla risposta del server, rimuovere i caratteri aggiuntivi presenti nel messaggio e reinviarlo.

Possiamo modificare lo script in questo modo:

```py
from pwn import *

conn = remote('challenges.hackademint.org', 30000)

conn.recvuntil(b"Saisissez OK pour continuer >")
conn.sendline(b"OK")

conn.recvuntil(b"Envoie-les un par ligne")

f0 = 0
f1 = 1

conn.sendline(str(f0).encode())
conn.sendline(str(f1).encode())

for i in range(2, 30):
    fn = f0 + f1
    conn.sendline(str(fn).encode())
    f0 = f1
    f1 = fn

conn.recvuntil(b"Voici un nombre : ")

num = conn.recvuntil(b".")
num = num.strip(b". \n\r")

conn.recvuntil(b"moi :")
conn.sendline(num)

response = conn.recvall()
log.info(response.decode())
```

Eseguendo lo script ottengo finalmente la flag:

<img src="flag.png">

---

## Flag

```
Star{n3tk1tty_f0r_ev3r}
```
