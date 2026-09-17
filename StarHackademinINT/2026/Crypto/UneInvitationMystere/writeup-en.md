# Une invitation mystère

**Competition:** StarHackademINT 2026 <br>
**Category:** Crypto

<img src="challenge.png">

---

## Solution

The challenge already gives us an important clue: **Caesar**. We therefore need to apply a **Caesar cipher** and find the correct shift that transforms the encrypted string:

```
Vwdu{Yhqlvh}
```

into the expected format, i.e. starting with `Star`.

To decode it, we can use **CyberChef**. We enter the encrypted string and use the ROT13 operation, setting the parameters so that it rotates both uppercase and lowercase letters.

<img src="flag.png">

After trying different values, the correct shift is 23.

---

## Flag
```
Star{Venise}
```