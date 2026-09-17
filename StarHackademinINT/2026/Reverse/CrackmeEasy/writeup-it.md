# Crackme Easy

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Reverse

<img src="challenge.png">

---

## Soluzione

Ci viene fornito un binario ELF e la challenge ci informa che il suo comportamento è nascosto dietro una sorta di maschera, suggerendo quindi la presenza di un meccanismo di offuscamento. L'obiettivo è individuare la password corretta che permette al programma di validare l'input.

La prima cosa che faccio è effettuare una breve fase di ricognizione:

<img src="recon.png">

Il file è quindi un eseguibile **ELF 64-bit per x86-64** e risulta **stripped**, quindi non contiene i simboli originali.

Dopo la fase di ricognizione, rendo il file eseguibile e provo a lanciarlo:

<img src="exec.png">

Il programma richiede quindi un argomento contenente la password. Provando con una stringa arbitraria, ci restituisce quel messaggio.

A questo punto devo individuare la password corretta.

Per analizzare il binario utilizzo Ghidra: creo un nuovo progetto, importo il file e lo apro tramite CodeBrowser.

Dal decompilato si osserva la funzione che contiene la logica di verifica della password.

<img src="function_pass.png">

Il decompilatore ci permette di analizzare il comportamento del binario sotto forma di **pseudo-C**. In particolare, la funzione mostrata di seguito contiene tutti i controlli utilizzati dal programma per verificare la password:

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

La prima condizione interessante è:

```C
sVar1 = strlen(*(char **)(param_2 + 8));

if (sVar1 != 0x36) {
    puts("Too Bad...");
    exit(0);
}
```

Il programma controlla quindi la lunghezza della password. `0x36` in esadecimale corrisponde a **54**, quindi l'input deve essere lungo esattamente 54 caratteri.

Successivamente ho notato numerosi controlli di questo tipo:

```C
if (*(char *)(*(long *)(param_2 + 8) + 0x1a) != '5') {
    puts("Too Bad...");
                /* WARNING: Subroutine does not return */
    exit(0);
}
```

In questo caso viene controllato il carattere situato all'offset `0x1a` (in decimale 26), che deve essere `'5'`.

Convertendo gli offset esadecimali in decimali e riordinando tutti i caratteri in base all'indice, è possibile ricostruire progressivamente la password.

<img src="flag.png">


---

## Flag

```
Star{L3_M45qu3_35t_B0n_M415_C357_T0uj0ur5_P45_C4_H31n}
```