# Fichier Cassé

**Competition:** StarHackademINT 2026 <br>
**Category:** Misc

<img src="challenge.png">

---

## Solution

We are given a `.docx` file. On **Windows**, opening it with **Word** will probably automatically repair the document and still show its content. On **Linux**, however, the file is not opened correctly and is reported as corrupted.

But knowing that a `.docx` file is basically a **ZIP archive** containing several XML files, I can ignore the issue of opening it and proceed directly to extracting its contents.

Once the archive is extracted, I check `word/document.xml` directly, where I can read the document content:

<img src="flag.png">

Here is the flag.

---

## Flag

```
Star{Br0k3n_F1l35_C4n_L34k_1nf0}
```