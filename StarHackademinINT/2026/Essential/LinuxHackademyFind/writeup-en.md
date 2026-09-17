# Linux Hackademy: Find

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

The challenge tells us that we need to find the `flag.txt` file with a size of 54 bytes. Once we connect via SSH, we can start by exploring the current directory:

<img src="list_folders.png">

We notice that there is a `flag.txt` in the current directory with only 10 bytes. We try to read it with `cat`, but the content consists only of unreadable characters. We also notice many directories.

We therefore need to search recursively inside the directories to find the correct `flag.txt`, i.e. the one with a size of 54 bytes.

An important clue is provided directly by the title of the challenge: `find` is the command that allows us to perform this search recursively.

We can use the following command:

```bash
find . -type f -size 54c
```

This command searches, starting from the current directory (`.`), for all files (`-type f`) with an exact size of 54 bytes (`-size 54c`).

The output shows the path to the correct `flag.txt`, which we can then read with `cat`:

<img src="flag.png">

This finally gives us the flag.

---

## Flag

```
Star{F1nD_1z_sUp3r_p0weRful_bU7_1t_isNt_7h3_onLy_w@y}
```