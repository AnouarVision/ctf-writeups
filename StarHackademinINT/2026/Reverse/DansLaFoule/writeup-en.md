# Dans la foule

**Competition:** StarHackademINT 2026 <br>
**Category:** Reverse

<img src="challenge.png">

---

## Solution

The challenge gives us an **ELF executable**. First, we analyze the file to understand what kind of binary we are dealing with:

<img src="recon.png">

The detail `not stripped` is good, because it means the binary still keeps its symbols, making the analysis easier.

At this point, before proceeding with a deeper code analysis, we can check whether readable strings are present in the binary. We therefore use **strings** and search directly for those containing Star:

<img src="flag.png">

---

## Flag

```
Star{P4sTr3sB13nCach3}
```