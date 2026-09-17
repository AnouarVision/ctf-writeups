# Fêter, CBC sa garde

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

Questa challenge sembra pensare di essere infattibile, addirittura ci fornisce direttamente il **backend** del sito.

Provo a vedere il codice di <a href="app.py">app.py</a>.

Ciò che si nota subito è che viene utilizzato **FastAPI** e che, durante il login, il server crea un cookie chiamato `id`:

```py
ct = chiffrer(pseudo)
response.set_cookie(key="id", value=ct)
```

Il valore inserito come pseudo viene quindi cifrato e successivamente salvato nel cookie.

La cifratura e la decifratura utilizzano **AES-CBC**:

<img src="CBC_encryption.png">
<img src="CBC_decryption.png">

Il mio obiettivo è arrivare a questa condizione:

```py
if pt == "admin":
        return templates.TemplateResponse(request, "main.html", {"title": "La Festa", "pseudo": pt, "flag": FLAG})
    return templates.TemplateResponse(request, "main.html", {"title": "La Festa", "pseudo": pt})
```

Se `pt` è uguale a `admin`, il server considera l'utente amministratore e passa la flag al template.

Il problema è che non posso semplicemente inserire `admin` come username, perché il server controlla esplicitamente la lunghezza:

<img src="admin.png">

```py
if len(pseudo) == 5:
    return JSONResponse(status_code=status. HTTP_400_BAD_REQUEST, content={"reponse": "Le pseudo ne peut pas être de longueur 5, comme ça je sais que t'es pas admin"})
```

Devo quindi trovare un modo per **non inviare mai admin al server come username** ma fare in modo che, durante la decifratura del cookie, il plaintext risultante sia proprio admin.

### Struttura del cookie

Per prima cosa effettuo un normale login con uno username qualsiasi da 1 a 16 caratteri (diverso da 5), meglio lavorare solo su un blocco:

<img src="cookie_admin.png">

Con **PKCS#7**, quando il plaintext è già multiplo della dimensione del blocco, viene aggiunto un **intero blocco di padding** mentre nel caso ad esempio di 8 byte ne aggiunge altri 8 per arrivare a 16 utilizzando come valore per rappresentare il padding 0x08.


Il cookie viene poi costruito così:

```py
return iv.hex() + "-" + ct.hex()
```

Nel mio caso, il cookie ottenuto è:

```
b8dcffab75ba096d4f293b92b3cfd0d5-b9668339d29402263e3750e6a5ec99d8
```

Posso dividerlo in:

`IV`  = b8dcffab75ba096d4f293b92b3cfd0d5

`C`  = b9668339d29402263e3750e6a5ec99d8

### Vulnerabilità di AES-CBC

La parte interessante è che, quando il server riceve il cookie, **si fida completamente dell'IV fornito dal client**:

```py
iv, ct = bytes.fromhex(p[0]), bytes.fromhex(p[1])

cipher = AES.new(key, mode=AES.MODE_CBC, iv=iv)

pt = unpad(cipher.decrypt(ct), 16).decode()
```

Non viene effettuato alcun controllo per verificare che l'`IV` non sia stato modificato.

Il primo blocco del plaintext, come mostrato nell’immagine sopra della decryption, viene calcolato così:

$$
P_1 = D_K(C_1) \oplus IV
$$

dove:

- \( P_1 \): primo blocco del plaintext
- \( C_1 \): primo blocco del ciphertext
- \( K \): chiave AES
- \( D_K(C_1) \): decifratura AES del blocco \( C_1 \) con la chiave \( K \)

Non posso ricavare la chiave `K`, quindi non posso altrettanto calcolare direttamente \( D_K(C_1)\) .

Tuttavia conosco il plaintext originale, perché l'ho scelto io:

$$
P_1 =
\texttt{adminAAA}
\Vert
\texttt{0x08}^{8}
$$

e conoscendo anche l'IV:

IV = b8dcffab75ba096d4f293b92b3cfd0d5

Posso ricavare \( D_K(C_1) \) senza conoscere la chiave.

Proprietà dello XOR, l'**invertibilità**:

$$
\boxed{D_K(C_1)=P_1\oplus IV}
$$

L'idea è quindi utilizzare il **CBC bit-flipping attack**.

Voglio trasformare il primo blocco originale:

$$
P_1 =
\texttt{adminAAA}\Vert\texttt{0x08}^{8}
$$

in questo

$$
P'_1 =
\texttt{admin}\Vert\texttt{0x0b}^{11}
$$

Dopo `unpad()`, gli undici byte 0x0b verranno rimossi e rimarrà: `admin`

Si mantiene invariato il ciphertext:

$$
C_1
$$

e si modifica solamente l'IV.

Il server calcolerà quindi:

$$
P'_1=D_K(C_1)\oplus IV'
$$

Sapendo che:

$$
D_K(C_1)=P_1\oplus IV
$$

Sostituendo:

$$
P'_1=(P_1\oplus IV)\oplus IV'
$$

Da questa equazione ricavo il nuovo IV:

$$
\boxed{IV'=P_1\oplus IV\oplus P'_1}
$$

Tutto questo l'ho scritto in Python:

```py
iv = bytes.fromhex("b8dcffab75ba096d4f293b92b3cfd0d5") # sostituiscilo con il tuo IV

plaintext = b"adminAAA" + b"\x08" * 8
target = b"admin" + b"\x0b" * 11

new_iv = bytes(a ^ b ^ c for a, b, c in zip(iv, plaintext, target))

print("Modified IV:", new_iv.hex())
```

<img src="modified_iv.png">

Prendo il nuovo IV calcolato e lo sostituisco a quello originale nel cookie, ovvero nella parte che si trova prima del trattino. Dopo aver modificato il cookie, ricarico la pagina e ottengo la flag:

<img src="flag.png">

Perché ha funzionato?

Quando il server lo decifrerà, calcolerà:

$$
\boxed{P'_1=D_K(C_1)\oplus IV'}
$$

e otterrà:

```
admin 0b 0b 0b 0b 0b 0b 0b 0b 0b 0b 0b
```

A questo punto `unpad()` rimuoverà gli undici byte `0x0b`:

```py
pt = unpad(cipher.decrypt(ct), 16).decode()
```

ottenendo: **admin**

La condizione:

```py
if pt == "admin":
```

diventa alla fine vera.

---

## Flag
```
Star{b3AuX_B!ts}
```