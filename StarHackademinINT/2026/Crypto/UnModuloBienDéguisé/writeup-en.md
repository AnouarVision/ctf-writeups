# Un modulo bien déguisé

**Competition:** StarHackademINT 2026 <br>
**Category:** Crypto

<img src="challenge.png">

---

## Solution

The challenge talks about Diffie and a certain **hidden modulus**. I had already understood that this was the **Diffie-Hellman key exchange protocol**, so the goal was to see how the shared key was generated and where the problem was.

The encryption code provided by the challenge is the following:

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

The part that interested me most was this:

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

To understand what is happening, I will use **Alice** and **Bob**.

In Diffie-Hellman, a generator `g` is chosen, while `a` and `b` are Alice and Bob's **private secrets**.

Alice computes:
$$
A = g^a
$$
and Bob computes:

$$
B = g^b
$$

The values `A` and `B` can be exchanged publicly.

At this point, both can compute the same shared secret:

$$
K = g^{a \cdot b}
$$

Indeed, Alice can compute:

$$
B^a = (g^b)^a = g^{a \cdot b}
$$

while Bob can compute:

$$
A^b = (g^a)^b = g^{a \cdot b}
$$

thus obtaining the same value.

The problem is that in normal Diffie-Hellman, this is done in a **finite group**, typically using a prime `p`, and the operations are performed modulo `p`:

$$
A = g^a \bmod p
$$

$$
B = g^b \bmod p
$$

In this way, given `g` and `A`, recovering `a` means solving a **discrete logarithm problem** (**DLP**):

$$
A \equiv g^a \pmod p
$$

To recover `a`:

$$
a = \log_g(A) \pmod p
$$

I would have to find the exponent `a` satisfying the congruence modulo `p`, and for sufficiently large values this **problem is computationally difficult**.

For further reading, I recommend this article: https://yuhi-sa.github.io/en/posts/20260614_diffie_hellman/1/

<img src="DLP.png">

So, starting from $$A = g^a$$, I can apply the logarithm in base `g`:

$$
\log_g(A) = a
$$

and similarly for `B`:

$$
\log_g(B) = b
$$

Once `a` and `b` are known, computing the shared key is easy:

$$
K = g^{a \cdot b}
$$

However, since Python's logarithm returns a **float**, I will use `round()` to get an integer again.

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

Running the script finally gives the flag:

<img src="flag.png">

---

## Flag
```
Star{ne_jamais_chiffrer_sans_modulo}
```