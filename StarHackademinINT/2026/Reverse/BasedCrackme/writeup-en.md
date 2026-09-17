# Based Crackme

**Competition:** StarHackademINT 2026 <br>
**Category:** Reverse

<img src="challenge.png">

---

## Solution

We are given an ELF binary. The first thing I do is perform a quick reconnaissance step:

<img src="recon.png">

The file is therefore an **ELF 64-bit x86-64 executable** and it is **not stripped**, so it contains the original symbols.

After the reconnaissance phase, I make the file executable and this time I wait before launching it.

After that, I make the file executable and proceed with static analysis using **Ghidra**.

From the decompiled code, the **main** function contains all the logic of the challenge. In particular, the program asks a series of questions and compares the user's answers via strcmp():

```C
bool main(void)

{
  bool bVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  int iVar6;
  int iVar7;
  long in_FS_OFFSET;
  int local_23c;
  byte local_238 [32];
  char local_218 [7];
  undefined1 local_211;
  undefined1 local_20c;
  char local_1d8 [64];
  char local_198 [15];
  char acStack_189 [4];
  undefined1 local_185;
  char local_158 [4];
  undefined1 local_154;
  char acStack_14f [4];
  undefined1 local_14b;
  undefined1 local_147;
  char local_118;
  undefined1 local_117;
  undefined1 local_115;
  undefined1 local_113;
  byte local_d8 [64];
  char local_98 [7];
  undefined1 local_91;
  char acStack_7f [39];
  char local_58 [5];
  char acStack_53 [4];
  undefined1 local_4f;
  char acStack_4e [2];
  undefined1 local_4c;
  undefined1 local_4b;
  undefined1 local_4a;
  undefined1 local_49;
  undefined1 local_48;
  undefined1 local_47;
  undefined1 local_46;
  undefined1 local_45;
  undefined1 local_44;
  undefined1 local_43;
  char acStack_42 [2];
  undefined1 local_40;
  undefined1 local_3f;
  char acStack_3e [2];
  undefined1 local_3c;
  undefined1 local_3a;
  undefined1 local_39;
  long local_10;

  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  puts(&DAT_00102008);
  printf("Quel est le format de flag du StarHackademINT ? > ");
  fgets(local_218,0x3f,stdin);
  iVar2 = strcmp(local_218,"Star{le_flag}\n");
  printf("Comment s\'appelle la mascotte de HackademINT ? > ");
  fgets(local_1d8,0x3f,stdin);
  iVar3 = strcmp(local_1d8,"Cody\n");
  printf(&DAT_00102100);
  fgets(local_198,0x3f,stdin);
  iVar4 = strcmp(local_198,"Shin Megami Tensei et ses spinoffs\n");
  printf("Quel est le meilleur film ? > ");
  fgets(local_158,0x3f,stdin);
  iVar5 = strcmp(local_158,"Les Rois de la glisse\n");
  printf("Quel est le meilleur club du campus ? > ");
  fgets(&local_118,0x3f,stdin);
  iVar6 = strcmp(&local_118,"kfcINT\n");
  printf("Pain au chocolat ou chocolatine ? > ");
  fgets((char *)local_d8,0x3f,stdin);
  strncpy(local_98,(char *)local_d8,0x40);
  local_238[0] = 0x70;
  local_238[1] = 0x61;
  local_238[2] = 0x69;
  local_238[3] = 0x6e;
  local_238[4] = 0x20;
  local_238[5] = 0x61;
  local_238[6] = 0x75;
  local_238[7] = 0x20;
  local_238[8] = 99;
  local_238[9] = 0x68;
  local_238[10] = 0x6f;
  local_238[0xb] = 0x63;
  local_238[0xc] = 0x6f;
  local_238[0xd] = 0x6c;
  local_238[0xe] = 0x61;
  local_238[0xf] = 0x74;
  local_238[0x10] = 0x3d;
  local_238[0x11] = 0x3d;
  local_238[0x12] = 99;
  local_238[0x13] = 0x61;
  local_238[0x14] = 0x63;
  local_238[0x15] = 0x61;
  local_238[0x16] = 0;
  for (local_23c = 0; local_23c < 0x1e; local_23c = local_23c + 1) {
    local_d8[local_23c] = local_d8[local_23c] ^ local_238[local_23c % 0x16];
  }
  iVar7 = strcmp((char *)local_d8,"3\t\x06\rO\r\x14T\n\x06\nOO\x0f\x04\x18\\\x1d\x15");
  bVar1 = iVar7 != 0 || (iVar6 != 0 || (iVar5 != 0 || (iVar4 != 0 || (iVar3 != 0 || iVar2 != 0))));
  if (bVar1) {
    puts(&DAT_00102290);
  }
  else {
    strncpy(local_58,local_218,5);
    strncpy(acStack_53,local_1d8,4);
    local_4f = local_211;
    strncpy(acStack_4e,acStack_189,2);
    local_4c = local_154;
    local_4b = local_14b;
    local_4a = local_147;
    local_49 = local_113;
    local_48 = local_211;
    local_47 = local_117;
    local_46 = local_115;
    local_45 = local_185;
    local_44 = local_154;
    local_43 = local_211;
    strncpy(acStack_42,acStack_14f,2);
    local_40 = local_211;
    local_3f = local_91;
    strncpy(acStack_3e,acStack_7f,4);
    local_3a = local_20c;
    local_3c = local_211;
    local_39 = 0;
    printf(&DAT_00102210,local_58);
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return bVar1;
}
```

The first five answers are hardcoded:
- Star{le_flag}
- Cody
- Shin Megami Tensei et ses spinoffs
- Les Rois de la glisse
- kfcINT

However, the last question remains: **Pain au chocolat ou chocolatine ? >**

At first glance, one might think it is enough to answer **Pain au chocolat**, but analyzing the following code reveals something quite strange.

The answer is first copied to `local_98` and then a byte-by-byte XOR is applied:

```C
for (local_23c = 0; local_23c < 0x1e; local_23c = local_23c + 1){
    local_d8[local_23c] = local_d8[local_23c] ^ local_238[local_23c % 0x16];
}
```

I want to point out that the vector used as the key was constructed manually in the code.

Converting these values to ASCII gives the string:
```
pain au chocolat==caca
```

The user's answer is therefore transformed via XOR and then compared with a second string:

```C
iVar7 = strcmp((char *)local_d8, "3\t\x06\rO\r\x14T\n\x06\nOO\x0f\x04\x18\\\x1d\x15");
```

This check shows that the last answer must be **Chocolatine, cela va** (obtained from the XOR between the key and the second string), which is indeed the answer that also passes the final check.

I should also mention one detail about the length. The string: `"3\t\x06\rO\r\x14T\n\x06\nOO\x0f\x04\x18\\\x1d\x15"` contains 19 bytes. However, in memory, a C string is automatically terminated by a `\0` byte. The array therefore contains 20 bytes in total.

The terminating `\0` present in the target is thus transformed via XOR into the character `'a'`.

<img src="first_part_flag.png">

Unfortunately, it would have been nice if it ended with the complete flag, but it is truncated.

I admit I worried a lot; I went back to the code to understand what I had missed.

The missing piece is due to the way the binary builds the flag. After verifying that all the answers are correct, the program takes individual bytes from the previous answers and inserts them consecutively into a character array:

```C
strncpy(local_58, local_218, 5);
strncpy(acStack_53, local_1d8, 4);
local_4f = local_211;
strncpy(acStack_4e, acStack_189, 2);
local_4c = local_154;
local_4b = local_14b;
local_4a = local_147;
local_49 = local_113;
local_48 = local_211;
local_47 = local_117;
local_46 = local_115;
local_45 = local_185;
local_44 = local_154;
local_43 = local_211;
strncpy(acStack_42, acStack_14f, 2);
local_40 = local_211;
local_3f = local_91;
strncpy(acStack_3e, acStack_7f, 4);
local_3a = local_20c;
local_3c = local_211;
local_39 = 0;
```

In this way, the program progressively builds a string using characters taken from the answers given to the various questions, including the first five.

The first instructions are fairly intuitive:

```C
strncpy(local_58, local_218, 5);
strncpy(acStack_53, local_1d8, 4);
```

These correspond to `Star{` and `Cody`.

I already have a small piece of the flag: **Star{Cody**. It then continues by adding single bytes from the buffers of the previous answers.

Returning to the sixth question, after:

```C
strncpy(local_98, (char *)local_d8, 0x40);
```

the contents of `local_d8` are copied beyond the declared limits of `local_98`.

This allows the program to recover subsequent characters of the sixth answer via `local_91` and `acStack_7f`.

Putting together everything that is already certain, I get:

**Star{Cody_seRaiT_fIeR_de_t??_?}**

The three question marks correspond to bytes 25, 26 and 28 of the sixth answer. The byte 27, instead, is also used in constructing the flag, but its value must be `_`, which is why an underscore already appears in the flag.

At this point we need to determine how long the sixth answer should be.

We recall that the XOR loop modifies the first 30 bytes of `local_d8`, but the comparison with `strcmp()` effectively verifies the resulting string up to the `\0` present in the answer.

To pass this check, it is necessary to maintain the initial characters of the answer correctly: **"Chocolatine, cela va"**.

Anything added after "Chocolatine, cela va" is not compared against a specific string by the logic of the previous answers. If additional characters are subsequently added in those positions, they will then be used to construct the flag.

<img src="flag.png">

---

## Flag

```
Star{Cody_seRaiT_fIeR_de_toi_!}
```