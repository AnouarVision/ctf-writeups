# Based Crackme

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Reverse

<img src="challenge.png">

---

## Soluzione

Ci viene fornito un binario ELF. La prima cosa che faccio è effettuare una breve fase di ricognizione:

<img src="recon.png">

Il file è quindi un eseguibile **ELF 64-bit per x86-64** e risulta **not stripped**, quindi contiene i simboli originali.

Dopo la fase di ricognizione, rendo il file eseguibile e questa volta aspetto prima di lanciarlo.

Dopo questa fase, rendo il file eseguibile e procedo con l'analisi statica utilizzando **Ghidra**.

Dal decompilato, la funzione **main** contiene tutta la logica della challenge. In particolare, il programma pone una serie di domande e confronta le risposte dell'utente tramite strcmp():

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
  local_238[0xb] = 99;
  local_238[0xc] = 0x6f;
  local_238[0xd] = 0x6c;
  local_238[0xe] = 0x61;
  local_238[0xf] = 0x74;
  local_238[0x10] = 0x3d;
  local_238[0x11] = 0x3d;
  local_238[0x12] = 99;
  local_238[0x13] = 0x61;
  local_238[0x14] = 99;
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

Le prime cinque risposte sono hardcoded:
- Star{le_flag}
- Cody
- Shin Megami Tensei et ses spinoffs
- Les Rois de la glisse
- kfcINT

Rimane però l'ultima domanda: **Pain au chocolat ou chocolatine ? >**

A un primo sguardo si potrebbe pensare che sia sufficiente rispondere **Pain au chocolat**, ma analizzando il codice successivo si nota qualcosa di abbastanza strano.

La risposta viene prima copiata in `local_98` e viene poi applicato uno XOR byte per byte:

```C
for (local_23c = 0; local_23c < 0x1e; local_23c = local_23c + 1){
    local_d8[local_23c] = local_d8[local_23c] ^ local_238[local_23c % 0x16];
}
```

Vorrei far notare come il vettore utilizzato come chiave è stato costruito manualmente nel codice.

Convertendo questi valori in ASCII, otteniamo la stringa:
```
pain au chocolat==caca
```

La risposta dell'utente viene quindi trasformata tramite XOR e successivamente confrontata con una seconda stringa:

```C
iVar7 = strcmp((char *)local_d8, "3\t\x06\rO\r\x14T\n\x06\nOO\x0f\x04\x18\\\\\x1d\x15");
```

Questo controllo fa capire che l'ultima risposta deve essere **Chocolatine, cela va** (ottenuto dallo XOR tra la chiave e la seconda stringa), che è infatti la risposta che permette di superare anche l'ultimo controllo.

Aggiungo una cosa che riguarda la lunghezza. La stringa: `"3\t\x06\rO\r\x14T\n\x06\nOO\x0f\x04\x18\\\x1d\x15"` contiene 19 byte. Però, in memoria, una stringa C è automaticamente terminata da un byte \0. L'array contiene quindi 20 byte complessivi.

Il terminatore \0 presente nel target viene quindi trasformato, tramite XOR, nel carattere `'a'`.

<img src="first_part_flag.png">

Purtroppo sarebbe stato bello se fosse finita con la flag completa, risulta interrotto.

Ammetto di essermi preoccupato molto, sono ritornato al codice per capire cosa mi fosse sfuggito.

Il pezzo che mancava è dovuto al modo in cui il binario costruisce la flag. Dopo aver verificato che tutte le risposte siano corrette, il programma prende singoli byte dalle risposte precedenti e li inserisce consecutivamente in un array di caratteri:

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

In questo modo, il programma costruisce progressivamente una stringa utilizzando caratteri provenienti dalle risposte date alle varie domande, comprese le prime cinque.

Le prime istruzioni sono abbastanza intuitive:

```C
strncpy(local_58, local_218, 5);
strncpy(acStack_53, local_1d8, 4);
```

Corrispondo a Star{ e Cody.

Ho già ottenuto un piccolo pezzo della flag: **Star{Cody**. Continua poi aggiungendo singoli byte provenienti dai buffer delle risposte precedenti.

Ritornando alla sesta domanda, dopo:

```C
strncpy(local_98, (char *)local_d8, 0x40);
```

il contenuto di `local_d8` viene copiato oltre i limiti dichiarati di `local_98`.

Questo permette al programma di recuperare successivamente caratteri della sesta risposta tramite `local_91` e `acStack_7f`.

Mettendo insieme tutto quello che è già certo, ottengo:

**Star{Cody_seRaiT_fIeR_de_t??_?}**

I tre punti interrogativi corrispondono ai `byte 25`, `26` e `28` della sesta risposta. Il byte 27, invece, viene utilizzato anch'esso nella costruzione della flag, ma il suo valore deve essere _, motivo per cui nella flag compare già un underscore.

A questo punto bisogna quindi capire quanto deve essere lunga la sesta risposta.

Ci si ricorda che il ciclo XOR modifica i primi 30 byte di local_d8, ma il confronto con strcmp() verifica effettivamente la stringa risultante fino a \0 presente nella risposta.

Per superare questo controllo è necessario mantenere corretti i caratteri iniziali della risposta: **"Chocolatine, cela va"**.

Tutti ciò che viene aggiunto dopo "Chocolatine, cela va" non viene confrontato con una stringa specifica dalla logica delle risposte precedenti. Aggiungendo successivamente dei caratteri arbitrari nelle posizioni verranno poi utilizzate per costruire la flag.

<img src="flag.png">

---

## Flag

```
Star{Cody_seRaiT_fIeR_de_toi_!}
```