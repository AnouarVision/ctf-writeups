# Crackme Medium

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Reverse

<img src="challenge.png">

---

## Soluzione

Ci viene fornito un binario ELF. Come nella challenge **Based Crackme**, l'obiettivo è individuare l'input corretto che permetta al programma di raggiungere la condizione di successo.

La prima cosa che faccio è effettuare una breve fase di ricognizione:

<img src="recon.png">

Il file è quindi un eseguibile **ELF 64-bit per x86-64** e risulta **stripped**, quindi i simboli originali del programma non sono presenti.

Dopo questa prima analisi, rendo il file eseguibile ma questa volta evito di eseguirlo subito e procedo prima con l'**analisi statica** tramite **Ghidra**.

<img src="ghidra.png">

Individuo la funzione `FUN_004011a6` che a differenza del `main` della challenge *Based Crackme*, riceve come secondo parametro un puntatore alla lista degli argomenti della riga di comando e utilizza uno di questi argomenti come **nome di un file**.

Analizzando il pseudocodice C della funzione ottengo:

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
    printf("Can\'t open file %s\n",*(undefined8 *)(param_2 + 8));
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

All'inizio la funzione verifica che sia stato passato almeno un argomento oltre al nome del programma. Il file viene aperto in modalità binaria. Successivamente, il programma si porta alla fine del file e ne ricava la posizione corrente, che in questo contesto corrisponde alla sua dimensione in byte. Infine, la posizione del cursore viene riportata all'inizio del file, così da poter procedere con la lettura dei suoi byte.

La dimensione ottenuta viene confrontata con la variabile globale `DAT_004ba4f4`:

```c
if (uVar3 != DAT_004ba4f4) {
    puts("Too bad...");
    fclose(__stream);
                    /* WARNING: Subroutine does not return */
    exit(0);
}
```

il file che fornisco deve avere esattamente la dimensione memorizzata in `DAT_004ba4f4`.

Osservando la variabile nella **Disassembled View** di Ghidra:

<img src="dimension.png">

il valore è 0xB6471 = 746609 byte in decimale.

Il file deve essere esattamente di **746609 byte**.

Posso creare un file vuoto di questa dimensione con:

```bash
truncate -s 746609 file.bin
```
Questo permette di superare il controllo sulla dimensione ma non è sufficiente per raggiungere la condizione di successo.

Il controllo successivo è infatti:

```c
if ((byte)((byte)iVar1 ^ (char)iVar2 + (char)(iVar2 / 0xff)) != (&DAT_00404080)[(int)local_1c])
    break;
    local_1c = local_1c + 1;
```

Il `break` interrompe immediatamente il `while`.

L'obiettivo è quello di far in modo che questa condizione risulti vera per tutti i 746609 byte del file. In questo modo `local_1c` viene incrementato ad ogni iterazione fino a raggiungere:

$$
local_1c = 746609
$$

A quel punto poi viene verificata la condizione:
```c
if (DAT_004ba4f4 <= local_1c)
```

e viene eseguito:
```c
puts("GG! The Flag is in the file you used to get here ;)");
      fclose(__stream);
```

Una cosa che mi è apparsa strana è vedere

```c
iVar2 = rand();
```

senza srand() per impostare il seed.

Sono andato sulla documentazione della funzione `rand()`, guardate bene quello che è scritto:

<img src="rand.png">

Esattamente, se non viene effettuata alcuna chiamata a `srand()`, lo stato iniziale del generatore pseudocasuale rimane quello predefinito cioè 1.

Indicando con \(F_i\) il byte i-esimo del file, \(R_i\) il valore restituito dalla i-esima chiamata a `rand()` e \(E_i\) il byte i-esimo dell'array contenuto a partire da `DAT_00404080`.

Il programma verifica, per ogni posizione `i`, la condizione:

```c
(byte)((byte)iVar1 ^ (char)iVar2 + (char)(iVar2 / 0xff)) == (&DAT_00404080)[local_1c]
```

Per la precedenza degli operatori in C, l'operazione di somma viene eseguita prima dello XOR. Posso riscrivere la condizione formalizzandola matematicamente:

$$
F_i \oplus
\left(
\operatorname{char}(R_i)
+
\operatorname{char}\left(\frac{R_i}{255}\right)
\right)
= E_i
$$

Definisco quindi:

$$
K_i =
\operatorname{char}(R_i)
+
\operatorname{char}\left(\frac{R_i}{255}\right)
$$

La condizione verificata dal programma diventa semplicemente:

$$
F_i \oplus K_i = E_i
$$

Ora sfrutto una proprietà fondamentale dello XOR:

$$
(a \oplus b) \oplus b = a
$$

Infatti, applicando \(K_i\) a entrambi i membri ottengo:

$$
E_i \oplus K_i
$$

e allora:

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

Pertanto, conoscendo la sequenza di `rand()` e i byte dell'array `DAT_00404080`, posso calcolare direttamente ogni byte del file richiesto.

A questo punto devo recuperare proprio l'array `DAT_00404080` dal binario.

Per farlo bisogna distinguere tra **indirizzo virtuale** dove la sezione si trova in memoria quando il programma è in esecuzione mentre **offset** dove si trova fisicamente sul file su disco.

Poiché devo estrarre i byte direttamente dal binario, mi interessa determinare il corrispondente **file offset** dell'indirizzo `DAT_00404080`.

Su Ghidra cliccando nel pseudocodice C `&DAT_00404080` e guardando su **Window** -> **Memory Map**, mi mostra tutti i blocchi di memoria (.text, .data, .bss, ...) con colonne come Start, End, Length e una colonna **Byte Source**.

Mi interessa il blocco **.data**:

<img src="data.png">

mostra:

```c
Byte Source: crackme_medium[0x3060, 0xb6498]
```

La sezione .data inizia a partire dall'offset 0x3060 all'interno del file con una dimensione di 0xb6498 byte.

Per trasformare un **virtual address** appartenente a questa sezione nel corrispondente **file offset** utilizzo la relazione:

$$
0x3060 + (va - 0x404060)
$$

dove `0x404060` è l'indirizzo virtuale di inizio della sezione **.data** vista su **Memory Map**.

<img src="offset.png">

Per riprodurre la sequenza generata dal programma utilizzerò **ctypes**, che permette di caricare la **libc** e chiamare direttamente `rand()`, specificandone il tipo restituito con `ctypes.c_int`. Utilizzerò invece **struct** per interpretare i 4 byte di `DAT_004ba4f4` come un intero unsigned a 32 bit in **formato little-endian**. Perché? Durante la fase di ricognizione, ho identificato il binario come **LSB**.

Posso ora automatizzare l'intero procedimento con Python:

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

Eseguendo lo script e aprendo il file, ottengo la flag:

<img src="flag.png">

---

## Flag
```
Star{C4n7_h1d3_w1th_f4k3_r4nd0mn355}
```