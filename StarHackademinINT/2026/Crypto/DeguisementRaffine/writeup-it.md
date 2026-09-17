# Déguisement Raffiné

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

Ci viene allegato uno script Python con il seguente contenuto:

```py
from flag import FLAG
import random as rd

charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_-!"

def f(a,b,n,x):
	return (a*x+b)%n

def encrypt(message,a,b,n):
	encrypted = ""
	for char in message:
		x = charset.index(char)
		x = f(a,b,n,x)
		encrypted += charset[x]

	return encrypted

n = len(charset)
a = rd.randint(2,n-1)
b = rd.randint(1,n-1)

print(encrypt(FLAG,a,b,n))

# ENCRYPTED FLAG : ZnBsgvWYhC5bw{xR5sbwvCnbs5XhXpbI9SL
```

Quello che dobbiamo fare è trovare un modo per **decriptare la flag**.

Una prima osservazione è che i valori `a` e `b` vengono generati casualmente tramite **random**, però sappiamo comunque gli intervalli utilizzati. In particolare, `a` può assumere valori da 2 a 66, mentre `b` da 1 a 66, dato che `n = 67`.

Bisogna provare tutte le possibili combinazioni di `a` e `b` e verificare quale produce una stringa che abbia il formato di una flag, ovvero che inizi con `Star{`.

Prima di procedere, voglio però capire meglio il funzionamento della cifratura. Per questo ho modificato temporaneamente il codice impostando la costante `FLAG` a **Star{}**.

In questo modo posso utilizzare un ambiente di debugging per osservare come vengono trasformati i singoli caratteri. Per questo test utilizzerò **PyCharm**.

È sufficiente impostare un breakpoint sulla chiamata alla funzione `encrypt()`:

<img src="breakpoint.png">

La parte interessante della cifratura è questa:
$$
(a * x + b) \% n
$$

un'**equazione modulare**.

Ad esempio, supponiamo di avere:

$$
(12 \cdot 10 + 15) \bmod 67
$$

Prima calcoliamo:

$$
12 \cdot 10 + 15 = 135
$$

e poi applichiamo il modulo:

$$
135 \bmod 67 = 1
$$

Quindi, se conoscessimo il risultato `1`, dovremmo risolvere:

$$
12x + 15 \equiv 1 \pmod{67}
$$

Per decriptare bisogna quindi ricavare `x` a partire dal valore cifrato. Per farlo è necessario utilizzare **l'inverso modulare** di `a`. Calcolarlo manualmente utilizzando **l'algoritmo di Euclide esteso** è possibile, ma Python mette già a disposizione una funzione che ci permette di farlo cioè **`pow(a, -1, n)`**.

Definisco quindi una funzione `decrypt()` che esegua il procedimento inverso rispetto a `encrypt()`:

```py
import random as rd

FLAG = "Star{}"
charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_-!"
encrypted = "ZnBsgvWYhC5bw{xR5sbwvCnbs5XhXpbI9SL"

def f(a, b, n, x):
    return (a * x + b) % n

def encrypt(message, a, b, n):
    encrypted = ""
    for char in message:
        x = charset.index(char)
        x = f(a, b, n, x)
        encrypted += charset[x]

    return encrypted

def decrypt(message, a, b, n):
    decrypted = ""

    for char in message:
        y = charset.index(char)

        # y = (a*x + b) mod n
        # a*x = y - b mod n
        # x = (y - b) * a^(-1) mod n
        x = ((y - b) * pow(a, -1, n)) % n
        decrypted += charset[x]
    return decrypted

n = len(charset)
a = rd.randint(2, n - 1)
b = rd.randint(1, n - 1)

print(encrypt(FLAG, a, b, n))

for a in range(2, n):
    for b in range(1, n):
        decrypted = decrypt(encrypted, a, b, n)

        if decrypted.startswith("Star{"):
            print(f"a = {a}, b = {b}")
            print(decrypted)

# ENCRYPTED FLAG : ZnBsgvWYhC5bw{xR5sbwvCnbs5XhXpbI9SL
```

La formula utilizzata per invertire la cifratura è:

$$
y \equiv ax+b \pmod n
$$

da cui:

$$
x \equiv (y-b)\cdot a^{-1} \pmod n
$$

Inoltre, ciclando in questo modo troviamo automaticamente i valori corretti di a e b e ci si porta la flag.

<img src="flag.png">

---

## Flag
```
Star{4fFin3_c1ph3r_c4nt_r3sisT_yOu}
```