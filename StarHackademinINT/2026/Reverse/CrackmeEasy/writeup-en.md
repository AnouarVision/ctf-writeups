# Crackme Easy

**Competition:** StarHackademINT 2026 <br>
**Category:** Reverse

<img src="challenge.png">

---

## Solution

We are given an ELF binary and the challenge tells us that its behavior is hidden behind a kind of mask, suggesting the presence of an obfuscation mechanism. The goal is to find the correct password that allows the program to validate the input.

The first thing I do is perform a brief reconnaissance phase:

<img src="recon.png">

The file is therefore an **ELF 64-bit x86-64 executable** and it is **stripped**, so it does not contain the original symbols.

After the reconnaissance phase, I make the file executable and try to run it:

<img src="exec.png">

The program therefore asks for an argument containing the password. Trying with an arbitrary string returns that message.

At this point, I must determine the correct password.

To analyze the binary, I use Ghidra: I create a new project, import the file, and open it with CodeBrowser.

From the decompiled code, one can observe the function that contains the password verification logic.

<img src="function_pass.png">

The decompiler allows us to analyze the behavior of the binary in the form of **pseudo-C**. In particular, the function shown below contains all the checks used by the program to verify the password:

```C
void FUN_00401146(int param_1,long param_2)

{
  size_t sVar1;

  if (param_1 < 2) {
    puts("Usage : ./crackme_easy [PASSWORD]");
                    /* WARNING: Subroutine does not return */
    exit(1);
  }
  sVar1 = strlen(*(char **)(param_2 + 8));
  if (sVar1 != 0x36) {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x1e) != '5') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x25) != '0') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 9) != '4') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x1a) != '5') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x21) != 'T') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0xe) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x2d) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x17) != 'M') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 2) != 'a') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x2e) != 'C') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 1) != 't') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x1b) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x33) != '1') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x19) != '1') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x1c) != 'C') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x20) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0xf) != '3') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x15) != 'n') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 7) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x11) != 't') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x13) != 'B') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x2a) != 'P') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x1d) != '3') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x27) != 'r') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x16) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x23) != 'u') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x2c) != '5') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x2f) != '4') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x32) != '3') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 10) != '5') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 8) != 'M') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x22) != '0') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 5) != 'L') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x29) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 3) != 'r') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x24) != 'j') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x12) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x35) != '}') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x18) != '4') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x2b) != '4') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x30) != '_') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0xc) != 'u') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x1f) != '7') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x34) != 'n') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x26) != 'u') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (**(char **)(param_2 + 8) != 'S') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x14) != '0') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0xb) != 'q') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x28) != '5') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x31) != 'H') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0xd) != '3') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 0x10) != '5') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 6) != '3') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  if (*(char *)(*(long *)(param_2 + 8) + 4) != '{') {
    puts("Too Bad...");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  puts("GG!");
                    /* WARNING: Subroutine does not return */
  exit(0);
}
```

The first interesting condition is:

```C
sVar1 = strlen(*(char **)(param_2 + 8));

if (sVar1 != 0x36) {
    puts("Too Bad...");
    exit(0);
}
```

The program therefore checks the length of the password. `0x36` in hexadecimal corresponds to **54**, so the input must be exactly 54 characters long.

Then I noticed many checks of this type:

```C
if (*(char *)(*(long *)(param_2 + 8) + 0x1a) != '5') {
    puts("Too Bad...");
                /* WARNING: Subroutine does not return */
    exit(0);
}
```

In this case, the character at offset `0x1a` (decimal 26) is checked and must be `'5'`.

By converting the hexadecimal offsets to decimal and reordering all characters by index, it is possible to reconstruct the password step by step.

<img src="flag.png">

---

## Flag

```
Star{L3_M45qu3_35t_B0n_M415_C357_T0uj0ur5_P45_C4_H31n}
```