# Linux Hackademy : Fichier Caché

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

The challenge tells us that some files were hidden. Trying to list the directory contents with `ls` shows no files.

The word **"hidden"** is an important clue: on Linux, hidden files are identified by a dot (`.`) at the beginning of their name and are not shown by default by `ls`.

To display them, we can use `ls -la`:

```bash
ls -la
```

In this case, the `-a` option is the relevant one because it shows **all files**, including hidden ones.

```bash
ls -la
```

<img src="flag.png">

---

## Flag
```
Star{H0_nO_17_W@s_s0o0o0_w311_H1D3n_bUt_I_f0und_17}
```