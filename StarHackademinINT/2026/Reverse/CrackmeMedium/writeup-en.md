# Crackme Medium

**Competition:** StarHackademINT 2026 <br>
**Category:** Reverse

<img src="challenge.png">

---

## Solution

We are given an ELF binary. As in the **Based Crackme** challenge, the goal is to find the correct input that allows the program to reach the success condition.

The first thing I do is perform a brief reconnaissance phase:

<img src="recon.png">

The file is therefore an **ELF 64-bit x86-64 executable** and it is **stripped**, so the program's original symbols are not present.

After this initial analysis, I make the file executable but avoid running it immediately and proceed first with **static analysis** using **Ghidra**.

<img src="ghidra.png">

I identify the function `FUN_004011a6`, which, unlike the `main` in the *Based Crackme* challenge, receives as its second parameter a pointer to the command-line argument list and uses one of these arguments as a **file name**.

By analyzing the C pseudocode of the function, I obtain:

```c
void FUN_004011a6(int param_1,long param_2)

{
  int iVar1;
  int iVar2;
  FILE *__stream;
  ulong uVar3;
  uint local_1c;

  if (param_1 < 2) {
    puts("Usage : ./crackme_medium [FILE]");
                    /* WARNING: Subroutine does not return */
    exit(1);
  }
  __stream = fopen(*(char **)(param_2 + 8),"rb");
  if (__stream == (FILE *)0x0) {
    printf("Can't open file %s\n",*(undefined8 *)(param_2 + 8));
                    /* WARNING: Subroutine does not return */
    exit(1);
  }
  fseek(__stream,0,2);
  uVar3 = ftell(__stream);
  fseek(__stream,0,0);
  if (uVar3 != DAT_004ba4f4) {
    puts("Too bad...");
    fclose(__stream);
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  local_1c = 0;
  while( true ) {
    if (DAT_004ba4f4 <= local_1c) {
      puts("GG! The Flag is in the file you used to get here ;)");
      fclose(__stream);
                    /* WARNING: Subroutine does not return */
      exit(0);
    }
    iVar1 = getc(__stream);
    iVar2 = rand();
    if ((byte)((byte)iVar1 ^ (char)iVar2 + (char)(iVar2 / 0xff)) != (&DAT_00404080)[(int)local_1c])
      break;
    local_1c = local_1c + 1;
  }
  puts("Too Bad...");
  fclose(__stream);
                    /* WARNING: Subroutine does not return */
  exit(0);
}
```

At the beginning, the function checks that at least one argument beyond the program name has been passed. The file is opened in binary mode. After that, the program moves to the end of the file and reads its current position, which in this context corresponds to its size in bytes. Finally, the cursor position is reset to the beginning of the file so that the bytes can be read.

The size obtained is compared with the global variable `DAT_004ba4f4`:

```c
if (uVar3 != DAT_004ba4f4) {
    puts("Too bad...");
    fclose(__stream);
                    /* WARNING: Subroutine does not return */
    exit(0);
}
```

The file I provide must have exactly the size stored in `DAT_004ba4f4`.

Looking at the variable in Ghidra's **Disassembled View**:

<img src="dimension.png">

The value is `0xB6471 = 746609 bytes` in decimal.

The file must be exactly **746609 bytes**.

I can create an empty file of this size with:

```bash
truncate -s 746609 file.bin
```

This allows me to bypass the size check, but it is not enough to reach the success condition.

The next check is:

```c
if ((byte)((byte)iVar1 ^ (char)iVar2 + (char)(iVar2 / 0xff)) != (&DAT_00404080)[(int)local_1c])
    break;
    local_1c = local_1c + 1;
```

The `break` immediately exits the `while` loop.

The goal is to make this condition true for all 746609 bytes of the file. In that case, `local_1c` is incremented on every iteration until it reaches:

$$
local\_1c = 746609
$$

At that point, this condition is checked:
```c
if (DAT_004ba4f4 <= local_1c)
```

and then:
```c
puts("GG! The Flag is in the file you used to get here ;)");
      fclose(__stream);
```

One thing that seemed strange to me was seeing:

```c
iVar2 = rand();
```

without a call to `srand()` to set the seed.

I checked the documentation for `rand()`, and it says the following:

<img src="rand.png">

Exactly: if no call to `srand()` is made, the initial state of the pseudorandom generator remains the default one, which is 1.

Let $F_i$ be the $i$-th byte of the file, $R_i$ the value returned by the $i$-th call to `rand()`, and $E_i$ the $i$-th byte of the array stored starting at `DAT_00404080`.

The program verifies, for each position $i$, the condition:

```c
(byte)((byte)iVar1 ^ (char)iVar2 + (char)(iVar2 / 0xff)) == (&DAT_00404080)[local_1c]
```

Due to operator precedence in C, the addition is performed before XOR. I can rewrite the condition formally as:

$$
F_i \oplus
\left(
\operatorname{char}(R_i)
+
\operatorname{char}\left(\frac{R_i}{255}\right)
\right)
= E_i
$$

I define:

$$
K_i =
\operatorname{char}(R_i)
+
\operatorname{char}\left(\frac{R_i}{255}\right)
$$

The condition checked by the program becomes simply:

$$
F_i \oplus K_i = E_i
$$

Now I use a fundamental property of XOR:

$$
(a \oplus b) \oplus b = a
$$

Indeed, applying $K_i$ to both members gives:

$$
E_i \oplus K_i
$$

and then:

$$
\boxed{
F_i =
E_i \oplus
\left(
\operatorname{char}(R_i)
+
\operatorname{char}\left(\frac{R_i}{255}\right)
\right)
}
$$

Therefore, knowing the sequence of `rand()` and the bytes of the array `DAT_00404080`, I can directly compute every byte of the required file.

At this point, I need to recover the actual `DAT_00404080` array from the binary.

To do this, I need to distinguish between the **virtual address** where the section is located in memory when the program is running and the **offset** where it is physically located on disk.

Since I need to extract the bytes directly from the binary, I need to determine the corresponding **file offset** of address `DAT_00404080`.

In Ghidra, by clicking on `&DAT_00404080` in the C pseudocode and checking **Window** -> **Memory Map**, it shows all memory blocks (.text, .data, .bss, ...) with columns such as Start, End, Length, and a **Byte Source** column.

I am interested in the **.data** block:

<img src="data.png">

It shows:

```c
Byte Source: crackme_medium[0x3060, 0xb6498]
```

The .data section starts at offset `0x3060` inside the file, with a size of `0xb6498` bytes.

To convert a **virtual address** belonging to this section into the corresponding **file offset**, I use:

$$
0x3060 + (va - 0x404060)
$$

where `0x404060` is the virtual address of the start of the **.data** section shown in **Memory Map**.

<img src="offset.png">

To reproduce the sequence generated by the program, I will use **ctypes**, which allows loading the **libc** and calling `rand()` directly, specifying its return type with `ctypes.c_int`. I will use **struct** to interpret the 4 bytes of `DAT_004ba4f4` as an unsigned 32-bit integer in **little-endian** format. Why? During reconnaissance, I identified the binary as **LSB**.

I can now automate the whole procedure with Python:

```py
import struct
import ctypes

libc = ctypes.CDLL("libc.so.6")
libc.rand.restype = ctypes.c_int

data = open('crackme_medium', 'rb').read()
vaddr, foff = 0x404060, 0x3060

def va2off(va):
    return foff + (va - vaddr)

length = struct.unpack('<I', data[va2off(0x4ba4f4):va2off(0x4ba4f4)+4])[0]
array_bytes = data[va2off(0x404080): va2off(0x404080) + length]

random_bytes = bytes(libc.rand() % 255 for _ in range(length))

flag = bytes(a ^ b for a, b in zip(array_bytes, random_bytes))
open('flag.png', 'wb').write(flag)

print(length, len(array_bytes), len(random_bytes))
```

Running the script and opening the file, I get the flag:

<img src="flag.png">

---

## Flag
```
Star{C4n7_h1d3_w1th_f4k3_r4nd0mn355}
```