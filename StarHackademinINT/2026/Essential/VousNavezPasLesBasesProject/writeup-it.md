# Vous N'avez Pas Les Bases

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

La challenge ci fornisce 3 parti della flag e ci indica che sono state codificate utilizzando basi differenti.

```text
Partie 1 : 537461727b6a34
Partie 2 : Y0tfMGZfQQ==
Partie 3: 011011000100110001011111011000100011010001110011010001010101001101111101
```

Osservando le 3 stringhe, posso affermare che la prima è in esadecimale poiché composta esclusivamente da cifre (0-9) e lettere comprese tra a e f. La seconda è Base64 dato che contiene caratteri appartenenti a quell'alfabeto e termina con ==, padding di questa codifica e l'ultima è una sequenza binaria.

Per la decodifica ho utilizzato **CyberChef**, ma è possibile ottenere lo stesso risultato utilizzando le librerie standard di qualsiasi linguaggio di programmazione.

Dato che le operazioni richieste sono molto semplici, utilizzerò direttamente CyberChef.

### Parte 1: Esadecimale

Per la prima parte è sufficiente applicare l'operazione **From Hex**. Il risultato è:

<img src="part1.png">

### Parte 2: Base64

Applicando **From Base64** otteniamo:

<img src="part2.png">

### Parte 3: Binario

Applicando l'operazione From Binary otteniamo:

<img src="part3.png">

---

## Flag

```
Star{j4cK_0f_AlL_b4sES}
```
