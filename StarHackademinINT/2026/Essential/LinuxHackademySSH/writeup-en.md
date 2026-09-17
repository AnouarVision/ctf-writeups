# Linux Hackademy: SSH

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

This is one of the introductory challenges about the SSH protocol and the main Linux commands. The goal is to connect to the remote server and read the file containing the flag.

The challenge provides all the information needed to establish the connection: **hostname**, **port**, **username**, and **password**.

To connect, we use the command:

```bash
ssh username@hostname -p port
```

The `-p` option allows us to specify a port different from the default SSH port, which is 22.

Once we log in to the server, we can list the contents of the current directory with `ls`.

We therefore find the `flag.txt` file. We use `cat` to display its contents.

<img src="kittycat.png">

---

## Flag

```
Star{1sn7_mY_c@t_k@wA1ii1???}
```