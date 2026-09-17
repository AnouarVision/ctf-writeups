# Too Big and Too Small

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

La challenge ci fornisce un file Python. Analizzandolo, ho notato due 2 parti della flag cioè `flag1` e `flag2`, che vengono cifrati con RSA utilizzando due configurazioni differenti:

```py
from Crypto.Util.number import getStrongPrime

N1 = getStrongPrime(1024) * getStrongPrime(1024)
N2 = getStrongPrime(1024) * getStrongPrime(1024)

FLAG = int.from_bytes(b"Star{????????}")
flag1 = int.from_bytes(b"??????????????")
flag2 = int.from_bytes(b"??????????????")

assert flag1 ^ flag2 == FLAG

e1 = 3
encrypted_flag1 = pow(flag1, e1, N1)

e2 = 22500151912547023080704162368427732499717507683433872658294908887325920724827887674751914891784148007901156048456564523886335149762173263765311851102382140989794601716820861778590921952477766387640846603451020127177618435063023934340053193997118221503598150455533027890267533858747474018630536292203259340013198772318527177081420742522105612640224505129987336872620763209399941808648671674034390015635199098693321177512343090773290369372697602515165447074341778917019362906824879169186624990124877011448975650077409929203202497495472025396853054716256440007382321434742981315972637486997342585023140166732938025500001
encrypted_flag2 = pow(flag2, e2, N2)

data = {
    "N1" : N1,
    "e1" : e1,
    "encrypted_flag1" : encrypted_flag1,
    "N2" : N2,
    "e2" : e2,
    "encrypted_flag2" : encrypted_flag2
}

with open("data.txt", "w") as f:
    f.write(str(data))
```

Nel file <a href="data.txt">data.txt</a> posso trovare i 2 moduli, i 2 esponenti pubblici e i rispettivi ciphertext.

Già osservando i valori di `e1` ed `e2` posso individuare due configurazioni RSA vulnerabili.

### Prima parte: esponente pubblico piccolo

Un ricordo bellissimo della challenge **SéCuivrisé**, anche qui ho un esponente pubblico piccolo, `e = 3` ma questa volta la vulnerabilità riguarda soltanto la prima parte della flag.

La cifratura è

$$
c_1 \equiv flag_1^3 \pmod{N_1}.
$$

Poiché \(flag_1\) è molto corto (dal codice 14 byte) rispetto a \(N_1\) (2048 byte), vale

$$
flag_1^3 < N_1.
$$

Non avviene quindi alcuna riduzione modulo \(N_1\), per cui

$$
c_1 = flag_1^3.
$$

Posso recuperare direttamente \(flag_1\) calcolando la radice cubica intera di \(c_1\):

$$
flag_1 = \sqrt[3]{c_1}.
$$

In Python è sufficiente calcolare la **radice cubica intera** di \(c_1\) e convertire il risultato da intero a bytes:

```py

import gmpy2
from Crypto.Util.number import long_to_bytes

N1 = 18163022218629447295831303540310119980644977235188128349281339293960491083294444779270763457306142871616706476577170342289698227717951824006171042664990943041404455535663588590135327953818666819001704659594449637635176245655387778133785756735257600211198350627116125269381745357207348057854515794215574532100430131062960690714663957910091882929761909561965138038424106153851328733153457515522456220825065602581707282988160666219866527913214117694997361285094911597654678518125044517185223596000715137816445185648014642026779151761265630724343958132453913084654662931887717310004470526765885757055201531529571485205837
e1 = 3
c1 = 6022601050500393310394224616279897457831284760048095575949320075100774427380054815047015425867890123578524175675361634227665717633068063939939668449206447911195433266783582698493475738949454336933830197944350823781954944161250469517389573154361893436261125

root, exact = gmpy2.iroot(c1, 3)
flag1 = int(root)

print("flag1:", long_to_bytes(flag1))
```

Eseguendo ottengo:

<img src="part1.png">

### Seconda parte: Wiener

Passando ora alla seconda parte della flag. \(e_2\) è molto grande, 2047 bit cioè una dimensione quasi comparabile a quella di \(N_2\).

Il punto è che un esponente pubblico così grande può essere diciamo compatibile con un **esponente privato \(d_2\) scelto troppo piccolo**.

la relazione

$$
e_2*d_2 \equiv 1 \pmod{\varphi(N_2)},
$$

ossia

$$
e_2 = d_2^{-1} \pmod{\varphi(N_2)}.
$$

Se \(d_2\) è sufficientemente piccolo rispetto a \(N_2\), è possibile recuperarlo direttamente dalla coppia pubblica (\(N_2,e_2\)), senza dover fattorizzare \(N_2\).

In particolare, l'**attacco di Wiener** sfrutta le **frazioni continue** dell'approssimazione

$$
\frac{e_2}{\varphi(N_2)} \approx \frac{k}{d_2},
$$

dove \(N_2\) è un intero. I convergenti della frazione continua di (\(e_2,N_2\)) permettono di individuare il candidato corretto per \(d_2\).

Sempre sotto l'ipotesi:

$$
d_2 < \frac{1}{3}N_2^{1/4},
$$

La descrizione teorica dell'attacco è disponibile qui:

https://cryptohack.gitbook.io/cryptobook/untitled/low-private-component-attacks/wieners-attack

<img src="wiener.png">

Inizialmente, non sapevo che esistesse una libreria Python che implementasse già questo attacco:

<img src="owiener.png">

Il modulo **owiener** mi permette almeno di evitare di implementare manualmente il calcolo delle frazioni continue e la ricerca dei convergenti.

Posso applicarlo direttamente ai valori \(e_2\) e \(N_2\):

```py
import owiener
from Crypto.Util.number import long_to_bytes

N2 = 19572333752007139303638357289217817058719726232550329576427515800748178704081158591661523551298305749764277421925809826924052678834591298408855594066459522111416675297031284714901015996088771178652451645746697384357807157681299754290675946703806927459316002659035291932949667127196423286736288620705243992154679106314902693160992082333537611352685818051075948429720081940465555528407204849087942641536640686186359494373656799447472096756076127161412448201949078246154943172665514415684234279970621999227397688524405288867562643873552944109273165711878960193946165423550254763238907118417038981821400732560233002279019
e2 = 1439991216736989098770941941521184985835549470054032036692419082799217566592166169836212866092720922423241929913368625898731547227399818758464621805636796862252083232235869981542265381011919816051054732779996631445974927572174212035412377740902490610028351421334568892797541841862663776014911497496817499004470580513498709141908357238494597293091329789668176974205446459033105549626454001656741228538051577256928729829264651553444455943228231444082971887982481245096526392117944460396411053985128568029027970636923782595937692123867183573344028721547739734688474145471055541037346162201544275837097751704906723506801
c2 = 638326516218346217593257100168835471514307559967169953454090869751878004863882333300531331282338013346595326928315979203915906188309753337446493917465998416473835600214878062053786317969462482335246801342171369461830506464955292422700014072189478338873275235483263104734556923014416878141316977041462247548267671944867186354308516880568458675612385559167224874140253609981250982062528200331199223630636741901220051588473229210885138529282612104622268718406216314497822742295266444125917734201809345512205465747654350666150656032635891499270125776449467574341753655389522588086022077275886613344154356289118322446187

d2 = owiener.attack(e2, N2)

if d2:
    m = pow(c2, d2, N2)
    flag2 = long_to_bytes(m)

    print("d2 =", d2)
    print("flag2 =", flag2)
else:
    print("Wiener's Attack failed.")
```

Eseguendo lo script ottengo la seconda parte della flag:

<img src="part2.png">


### Recupero della flag

Avendo recuperato entrambe le parti della flag come sequenze di bytes. Posso ottenere la flag attraverso questa relazione:

$$
flag = flag_1 \oplus flag_2.
$$

Basta xorare tra i bytes corrispondenti delle due stringhe:

```py
flag1 = b'\t]\x8e\xf9V\xcf\x1bK2N\x97\xc2\x92\xa8\xb1\xd7BD\xbb\x12\xf3\xf4J\x0fa\xb3#\xad\x9a?\xb78\x96\xb5\xc7]'
flag2 = b'Z)\xef\x8b-\xed~im \xa4\xf1\xf6\x9d\xee\xe0r\x1b\xd9!\xac\x9e?:V\xecQ\x9c\xfdW\x80\x16\xb8\x9b\xe9 '

flag = bytes(a ^ b for a, b in zip(flag1, flag2))
print("FLAG:", flag.decode())
```

Eseguendo il codice ottengo finalmente la flag completa:

<img src="flag.png">

---

## Flag

```
Star{"e"_n33d5_70_b3_ju57_r1gh7....}
```