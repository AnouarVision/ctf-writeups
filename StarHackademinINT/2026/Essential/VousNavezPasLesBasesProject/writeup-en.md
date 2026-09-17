# Vous N'avez Pas Les Bases

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

The challenge provides 3 parts of the flag and indicates that they were encoded using different bases.

```text
Part 1: 537461727b6a34
Part 2: Y0tfMGZfQQ==
Part 3: 011011000100110001011111011000100011010001110011010001010101001101111101
```

Looking at the three strings, I can say that the first one is in hexadecimal because it is made up only of digits (0-9) and letters between a and f. The second one is Base64 because it contains characters from that alphabet and ends with `==`, which is the padding for this encoding. The last one is a binary sequence.

To decode them, I used **CyberChef**, but the same result can be obtained using the standard libraries of any programming language.

Since the required operations are very simple, I will use CyberChef directly.

### Part 1: Hexadecimal

For the first part, it is enough to apply the **From Hex** operation. The result is:

<img src="part1.png">

### Part 2: Base64

Applying **From Base64** gives:

<img src="part2.png">

### Part 3: Binary

Applying the **From Binary** operation gives:

<img src="part3.png">

---

## Flag

```
Star{j4cK_0f_AlL_b4sES}
```