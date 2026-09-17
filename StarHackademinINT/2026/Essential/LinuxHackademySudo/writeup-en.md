# Vous N'avez Pas Les Bases

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

The challenge tells us that the user `sudoku` owns the flag and has delegated the necessary permissions to recover it.

However, we are connected as **suuuudoo**, so we should check what privileges have been granted through **sudo**:

<img src="sudo.png">

<img src="privilege.png">

Using `man sudo`, we see that the `-l` option lists the commands the current user is authorized to run via `sudo`.

This means that `suuuudoo` can execute any command as the user `sudoku`.

<img src="option_u.png">

We can therefore use `sudo -u sudoku` to view the contents of their home directory. Among the files, we find `flag.txt`. We can then read it directly:

<img src="flag.png">

---

## Flag

```
Star{SUd0_1z_n07_@lOn3_th3rE_1z_@lz0_rUn0_4nd_d0aS}
```