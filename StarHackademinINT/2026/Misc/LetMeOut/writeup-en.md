# Let me out

**Competition:** StarHackademINT 2026 <br>
**Category:** Misc

<img src="challenge.png">

---

## Solution

As soon as we connect to the service via **SSH** and enter the password, we are immediately thrown into **Vim**:

<img src="vim.png">

We find ourselves inside a file called `message.txt`, opened in read-only mode.

At first, we try to exit by pressing Ctrl+C:

<img src="exit_vim.png">

After doing this, a message appears at the bottom left indicating how to exit the editor properly: simply type `:qa` and press Enter.

<img src="flag.png">

Once we run that command, we return to our shell.

At this point, we can list the files in the current directory with `ls` and find a file called `flag.txt`.

It is then enough to use `cat` to read its contents and finally obtain the flag.

---

## Flag

```
Star{Wo0aa@4_y0u_Go7_0u7_aNd_v1m_iz_ur_n3_fR1eNd}
```