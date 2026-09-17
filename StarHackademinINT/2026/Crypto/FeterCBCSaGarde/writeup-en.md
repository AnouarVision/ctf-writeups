# Fêter, CBC sa garde

**Competition:** StarHackademINT 2026 <br>
**Category:** Crypto

<img src="challenge.png">

---

## Solution

This challenge seems designed to look impossible; it even gives us the **backend** of the site directly.

I start by checking the code in <a href="app.py">app.py</a>.

What stands out immediately is that **FastAPI** is used and, during login, the server creates a cookie named `id`:

```py
ct = chiffrer(pseudo)
response.set_cookie(key="id", value=ct)
```

The value entered as the username is therefore encrypted and then saved in the cookie.

The encryption and decryption use **AES-CBC**:

<img src="CBC_encryption.png">
<img src="CBC_decryption.png">

My goal is to reach this condition:

```py
if pt == "admin":
        return templates.TemplateResponse(request, "main.html", {"title": "La Festa", "pseudo": pt, "flag": FLAG})
    return templates.TemplateResponse(request, "main.html", {"title": "La Festa", "pseudo": pt})
```

If `pt` is equal to `admin`, the server considers the user an administrator and passes the flag to the template.

The problem is that I cannot simply enter `admin` as the username, because the server explicitly checks the length:

<img src="admin.png">

```py
if len(pseudo) == 5:
    return JSONResponse(status_code=status. HTTP_400_BAD_REQUEST, content={"reponse": "Le pseudo ne peut pas être de longueur 5, comme ça je sais que t'es pas admin"})
```

So I need to find a way to **never send `admin` to the server as the username** but still make the decrypted cookie plaintext end up being exactly `admin`.

### Cookie structure

First, I perform a normal login with any username from 1 to 16 characters (other than 5), preferably working with only one block:

<img src="cookie_admin.png">

With **PKCS#7**, when the plaintext is already a multiple of the block size, an **entire padding block** is added; in the case of 8 bytes, it adds another 8 bytes to reach 16, using the value `0x08` to represent the padding.

The cookie is then built as follows:

```py
return iv.hex() + "-" + ct.hex()
```

In my case, the cookie obtained is:

```
b8dcffab75ba096d4f293b92b3cfd0d5-b9668339d29402263e3750e6a5ec99d8
```

I can split it into:

`IV` = b8dcffab75ba096d4f293b92b3cfd0d5

`C` = b9668339d29402263e3750e6a5ec99d8

### AES-CBC vulnerability

The interesting part is that when the server receives the cookie, it **trusts the IV provided by the client completely**:

```py
iv, ct = bytes.fromhex(p[0]), bytes.fromhex(p[1])

cipher = AES.new(key, mode=AES.MODE_CBC, iv=iv)

pt = unpad(cipher.decrypt(ct), 16).decode()
```

No check is performed to verify that the `IV` has not been modified.

The first block of plaintext, as shown in the decryption image above, is computed as:

$$
P_1 = D_K(C_1) \oplus IV
$$

where:

- \( P_1 \): first block of plaintext
- \( C_1 \): first block of ciphertext
- \( K \): AES key
- \( D_K(C_1) \): AES decryption of block \( C_1 \) with key \( K \)

I cannot recover the key `K`, so I also cannot directly calculate \( D_K(C_1) \).

However, I know the original plaintext, because I chose it:

$$
P_1 =
\texttt{adminAAA}
\Vert
\texttt{0x08}^{8}
$$

and I also know the IV:

IV = b8dcffab75ba096d4f293b92b3cfd0d5

I can therefore derive \( D_K(C_1) \) without knowing the key.

Property of XOR, its **invertibility**:

$$
\boxed{D_K(C_1)=P_1\oplus IV}
$$

The idea is therefore to use the **CBC bit-flipping attack**.

I want to transform the original first block:

$$
P_1 =
\texttt{adminAAA}\Vert\texttt{0x08}^{8}
$$

into this:

$$
P'_1 =
\texttt{admin}\Vert\texttt{0x0b}^{11}
$$

After `unpad()`, the eleven `0x0b` bytes will be removed and only `admin` will remain.

The ciphertext remains unchanged:

$$
C_1
$$

and only the IV is modified.

The server will therefore calculate:

$$
P'_1=D_K(C_1)\oplus IV'
$$

Knowing that:

$$
D_K(C_1)=P_1\oplus IV
$$

Substituting:

$$
P'_1=(P_1\oplus IV)\oplus IV'
$$

From this equation I derive the new IV:

$$
\boxed{IV'=P_1\oplus IV\oplus P'_1}
$$

I wrote everything in Python:

```py
iv = bytes.fromhex("b8dcffab75ba096d4f293b92b3cfd0d5") # replace with your IV

plaintext = b"adminAAA" + b"\x08" * 8
target = b"admin" + b"\x0b" * 11

new_iv = bytes(a ^ b ^ c for a, b, c in zip(iv, plaintext, target))

print("Modified IV:", new_iv.hex())
```

<img src="modified_iv.png">

I take the newly computed IV and replace the original one in the cookie, i.e. the part before the hyphen. After modifying the cookie, I reload the page and obtain the flag:

<img src="flag.png">

Why did it work?

When the server decrypts it, it will calculate:

$$
\boxed{P'_1=D_K(C_1)\oplus IV'}
$$

and obtain:

```
admin 0b 0b 0b 0b 0b 0b 0b 0b 0b 0b 0b
```

At this point, `unpad()` removes the eleven `0x0b` bytes:

```py
pt = unpad(cipher.decrypt(ct), 16).decode()
```

resulting in: **admin**

The condition:

```py
if pt == "admin":
```

becomes true.

---

## Flag
```
Star{b3AuX_B!ts}
```