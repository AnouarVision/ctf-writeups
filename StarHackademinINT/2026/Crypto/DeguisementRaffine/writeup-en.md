# Déguisement Raffiné

**Competition:** StarHackademINT 2026 <br>
**Category:** Crypto

<img src="challenge.png">

---

## Solution

We are given a Python script with the following content:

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

What we need to do is find a way to decrypt the flag.

A first observation is that the values `a` and `b` are generated randomly using `random`, but we still know the ranges used. In particular, `a` can take values from 2 to 66, while `b` can take values from 1 to 66, since `n = 67`.

We need to try all possible combinations of `a` and `b` and check which one produces a string with the format of a flag, i.e. one that starts with `Star{`.

Before proceeding, however I want to understand the encryption logic better. For this, I temporarily modified the code by setting the constant `FLAG` to `Star{}`.

In this way, I can use a debugging environment to observe how each character is transformed. For this test, I will use PyCharm.

It is enough to set a breakpoint on the call to `encrypt()`:

<img src="breakpoint.png">

The interesting part of the encryption is this:
$$
(a * x + b) \% n
$$

an **arithmetic modular equation**.

For example, suppose we have:

$$
(12 \cdot 10 + 15) \bmod 67
$$

First we calculate:

$$
12 \cdot 10 + 15 = 135
$$

and then apply the modulus:

$$
135 \bmod 67 = 1
$$

So, if we knew the result `1`, we would need to solve:

$$
12x + 15 \equiv 1 \pmod{67}
$$

To decrypt, we therefore need to recover `x` from the encrypted value. To do this, it is necessary to use the **modular inverse** of `a`. It can be computed manually using the **extended Euclidean algorithm**, but Python already provides a function for this: **`pow(a, -1, n)`**.

So I define a `decrypt()` function that performs the inverse of `encrypt()`:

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

The formula used to reverse the encryption is:

$$
y \equiv ax+b \pmod n
$$

due to which:

$$
x \equiv (y-b)\cdot a^{-1} \pmod n
$$

In addition, cycling this way automatically finds the correct values of `a` and `b` and the flag is revealed.

<img src="flag.png">

---

## Flag
```
Star{4fFin3_c1ph3r_c4nt_r3sisT_yOu}
```