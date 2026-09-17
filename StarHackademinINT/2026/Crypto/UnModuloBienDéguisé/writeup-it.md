# Un modulo bien déguisé

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

La challenge parla di Diffie e di un certo **modulo nascosto**. Avevo già capito che si trattava del **protocollo di scambio di chiavi Diffie-Hellman (DH)**, quindi si cerca di vedere come viene generata la chiave condivisa e dove si trova il problema.

Il codice dell'encrypt fornito dalla challenge è il seguente:

```py
from Crypto.Util.number import bytes_to_long,getStrongPrime
import os
import random
import hashlib
from Crypto.Util.Padding import pad
from Crypto.Cipher import AES
import sys

sys.set_int_max_str_digits(1000000000)

flag=b'Star{************}'

#------------------------------------------------
#On chiffre juste le message avec AES ici, voir decrypt.py pour déchiffrer ça. Demander de l'aide éventuellement pour cette partie

def encrypt_flag(shared_secret: int):
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    iv = os.urandom(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(flag, 16))
    data = {}
    data['iv'] = iv.hex()
    data['encrypted_flag'] = ciphertext.hex()
    return data
#------------------------------------------------

g = 2

a = random.getrandbits(13)
b = random.getrandbits(13)

A = pow(g,a)
B = pow(g,b)

K = pow(g,a*b)

envoi1 = {"g":g,"A":A}
envoi2 = {"B":B}

encrypted_message = encrypt_flag(K)

with open("output1.txt", "w") as f:
    f.write(str(envoi1))
with open("output2.txt", "w") as f:
    f.write(str(envoi2))
with open("output3.txt", "w") as f:
    f.write(str(encrypted_message))
```

La parte che mi ha interessato maggiormente è questa:

```py
g = 2

a = random.getrandbits(13)
b = random.getrandbits(13)

A = pow(g,a)
B = pow(g,b)

K = pow(g,a*b)

envoi1 = {"g":g,"A":A}
envoi2 = {"B":B}

encrypted_message = encrypt_flag(K)
```

Per capire meglio cosa sta succedendo, utilizzerò **Alice** e **Bob**.

In Diffie-Hellman viene scelto un generatore `g`, mentre `a` e `b` sono i **segreti privati** di Alice e Bob.

Alice calcola:
$$
A = g^a
$$
e Bob calcola:

$$
B = g^b
$$

I valori `A` e `B` possono essere scambiati pubblicamente.

A questo punto entrambi possono calcolare lo stesso segreto condiviso:

$$
K = g^{a \cdot b}
$$

Infatti Alice può calcolare:

$$
B^a = (g^b)^a = g^{a \cdot b}
$$

mentre Bob può calcolare:

$$
A^b = (g^a)^b = g^{a \cdot b}
$$

ottenendo quindi lo stesso valore.

Peccato che normalmente Diffie-Hellman viene costruito in un **gruppo finito**, tipicamente usando un primo `p` e le operazioni vengono effettuate modulo `p`:

$$
A = g^a \bmod p
$$

$$
B = g^b \bmod p
$$

In questo modo, dato `g` e `A`, recuperare a significa risolvere un **problema del logaritmo discreto** (**DLP**):

$$
A \equiv g^a \pmod p
$$

Per recuperare `a`:

$$
a = \log_g(A) \pmod p
$$

Dovrei trovare l'esponente `a` che soddisfa la congruenza modulo `p` e per valori abbastanza grandi questo **problema è computazionalmente difficile**.

Per approfondimento consiglio questo articolo: https://yuhi-sa.github.io/en/posts/20260614_diffie_hellman/1/


<img src="DLP.png">

Bene, quindi partendo da $$A = g^a$$ si può applicare il logaritmo in base `g`:

$$
\log_g(A) = a
$$

e analogamente per `B`:

$$
\log_g(B) = b
$$

Una volta ottenuti `a` e `b`, direi che calcolare la chiave condivisa è facile:

$$
K = g^{a \cdot b}
$$

Ricordando però che in Python il logaritmo restituisce un valore **float**, utilizzerò `round()` per ottenere nuovamente un intero.

```py
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import hashlib
import sys
import ast
import math

sys.set_int_max_str_digits(1000000000)

def is_pkcs7_padded(message):
    padding = message[-message[-1]:]
    return all(padding[i] == len(padding) for i in range(0, len(padding)))


def decrypt_flag(shared_secret: int, iv: str, ciphertext: str):
    # Derive AES key from shared secret
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    # Decrypt flag
    ciphertext = bytes.fromhex(ciphertext)
    iv = bytes.fromhex(iv)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = cipher.decrypt(ciphertext)

    if is_pkcs7_padded(plaintext):
        return unpad(plaintext, 16).decode('ascii')
    else:
        return plaintext.decode('ascii')

with open("output1.txt") as f:
    output1 = ast.literal_eval(f.read())

with open("output2.txt") as f:
    output2 = ast.literal_eval(f.read())

with open("output3.txt") as f:
    output3 = ast.literal_eval(f.read())

A = output1["A"]
B = output2["B"]

a = round(math.log2(A))
b = round(math.log2(B))

print("a =", a)
print("b =", b)

K = 2 ** (a * b)

shared_secret = K

iv = output3['iv']
ciphertext = output3['encrypted_flag']

print(decrypt_flag(shared_secret, iv, ciphertext))
```

Eseguendo lo script otteniamo finalmente la flag:

<img src="flag.png">

---

## Flag
```
Star{ne_jamais_chiffrer_sans_modulo}
```