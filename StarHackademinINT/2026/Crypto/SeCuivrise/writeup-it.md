# SéCuivrisé

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

Leggendo il testo della challenge, una delle prime cose che mi ha attirato l'attenzione è stato: `e = 3`.

Dato che chiaramente sono davanti a un'implementazione di **RSA**, un esponente pubblico così piccolo è subito un possibile punto debole.

Per approfondire i principali attacchi contro RSA, un paper che ho trovato particolarmente utile è **Twenty Years of Attacks on the RSA Cryptosystem**. È un lavoro abbastanza breve, ma molto denso e viene utilizzato anche come materiale didattico al MIT:

https://paperswelove.org/papers/twenty-years-of-attacks-on-the-rsa-cryptosystem-3db9105b/

Qui il pdf per leggere il contenuto completo:
https://crypto.stanford.edu/~dabo/papers/RSA-survey.pdf

La parte che mi interessa in questa challenge è quella relativa agli attacchi con **low public exponent**, cioè quando l'esponente pubblico `e` è piccolo:

<img src="low_public_exponent.png">

Ma come posso sfruttare questa situazione?

Passando alla challenge vera e propria, cerco di analizzare il codice:

```py
from Crypto.Util.number import *
import os

def xor(a,b):
    return bytes(i^j for i,j in zip(a,b))

flag = b"Star{???????????????}"
pad = os.urandom(256)

p = getStrongPrime(1024)
q = getStrongPrime(1024)

n = p * q

e = 3

to_cipher = xor(b"\x00" * (len(pad) - len(flag)) + flag, pad)

ct = pow(bytes_to_long(to_cipher), e, n)

open("output.txt", "w").write(f"""pad = {pad.hex()}
{ct = }
{n = }""")
```

Questo è file di output: <a href="output.txt">output.txt</a>

Ci viene dato il **pad** in esadecimale in chiaro, il **ciphertext** (`ct`), **modulo RSA** (`n`), **l'esponente pubblico** (`e`=3) e la **flag** anche se incompleta di 21 byte.

Sarebbe stato molto semplice se avessi avuto anche `to_cipher` in chiaro, sarebbe bastato fare lo XOR tra `to_cipher` e `pad` per recuperare direttamente la flag.

Indicherò con `M` il valore intero corrispondente a `to_cipher`. RSA ci fornisce soltanto:

$$
ct \equiv M^e \pmod n
$$

con:

$$
e=3.
$$

A questo punto potrei pensare di calcolare semplicemente la **radice cubica di ct** per recuperare `M`.

Purtroppo non è così banale.

L'attacco con la radice cubica funziona quando:
$$
M^3 < n.
$$

In quel caso infatti non avviene alcuna riduzione modulo `n`, quindi:

$$
ct = M^3
$$

e posso semplicemente calcolare:

$$
M = \sqrt[3]{ct}.
$$

Qui però `M` bisogna ricordarci che è lungo 256 byte mentre `n` è il prodotto di due primi da 1024 bit, quindi è un numero di circa 2048 bit.

Di conseguenza:

$$
M^3 \gg n$$

e la cifratura RSA effettua la riduzione modulo `n`:

$$
ct = M^3 \bmod n.
$$

Non posso recuperare `M` con una normale radice cubica intera.

La situazione però è molto più interessante perché conosco quasi completamente `M`.

Inoltre, la flag viene preceduta da:

```py
b"\x00" * (len(pad) - len(flag))
```


\[
\text{to\_cipher}
=
\underbrace{\text{pad}_{0..234}}_{\text{235 byte casuali}}
\;\|\;
\underbrace{\text{flag} \oplus \text{pad}_{235..255}}_{\text{21 byte}}
\]

Quindi, facendo lo XOR con il `pad`, i primi byte di `to_cipher` sono semplicemente uguali ai corrispondenti byte del `pad`.

L'unica parte sconosciuta è costituita dai byte corrispondenti alla flag.

Posso permettermi di scrivere:

$$
M = P + x
$$

dove `P` è la **parte nota** di `M`, ottenuta dal `pad` azzerando gli ultimi byte mentre `x` è la **parte incognita**, che contiene gli ultimi byte della flag.

$$
|x| \leq 21 \text{ byte}.
$$


Questa è esattamente la situazione in cui posso applicare **Coppersmith**.

Il **teorema di Coppersmith** permette di trovare piccole radici intere di un polinomio modulare.

Per un polinomio monico \(\text{}f(x)\in\mathbb{Z}_n[x]\text{}\) di grado \(\delta\), possiamo trovare radici \(x_0\) tali che:

$$
f(x_0)\equiv0\pmod n
$$

quando la radice è sufficientemente piccola; nel caso standard univariato, il bound teorico (deriva direttamente dalla teoria dei reticoli **LLL**) è:

$$
|x_0| < n^{1/\delta}.
$$

Nel mio caso il polinomio avrà grado:

$$
\delta=3.
$$

Dato che `n` è un modulo da circa 2048 bit:

$$
n^{1/3}\approx2^{2048/3}
\approx2^{682.67}.
$$

In byte:
$$
\frac{682.67}{8}\approx85.3\text{ byte}.
$$

Quindi il bound teorico è di circa 85 byte per la radice incognita x.

Io ho invece soltanto:

$$
21\text{ byte}=168\text{ bit}
$$

di informazione incognita.

Infatti:

$$
2^{168}\ll2^{682.67}.
$$

Sono ampiamente all'interno del limite teorico richiesto da Coppersmith.

### Costruzione del polinomio

Partendo dall'equazione RSA:

$$
ct\equiv M^3\pmod n.
$$

Sostituendo:

$$
M=P+x
$$

Ottengo:

$$
ct\equiv(P+x)^3\pmod n.
$$

Posso quindi costruire il polinomio:

$$
f(x)=(P+x)^3-ct.
$$

La radice che cerco è proprio il valore incognito `x`, perché:

$$
f(x)\equiv0\pmod n.
$$

In **Sage** posso costruire il polinomio e applicare `small_roots()`, sfruttando sempre il fatto che `x` è sufficientemente piccolo rispetto a `n`:

```py
pad = bytes.fromhex(
    "29756172065f091807f2acec1d0aac83cf5ff900a3c9e52fac14b73426102dab0580c3b65459f95dd763f209584412529f5503dd3b7c1663c04efe37de6940d34f63f3523638d293b9a0b73c7e0da78897fe99b2c623513107f8810dadbcfdc2e2593b099ee5496357b3c47cb058355fe0610c0bf31012b2ba229f9f69f9ac4e469facad3cc445977799e545d7f071f32590eec14c3872d17d59bea1d565019ce7978f5f6033069645d69a138b1d761ff9d99c2b3225749ef0c81db5ad356fb4ab20f32b1cf951ae0a141cae2c4290ca81ab94fda80408ee10018471ffd765582ea720da81aa98e00c49c37649f1142d095a46ce5937d2bc4e2d31c149e3c803"
)

c = 9514853692992473955624563391539455201136761973056474274809605907961409626835446642939979274405149608747934481580741349967457043573971256871759419709917623124986151181406215943328166930349734475499691457570129281656967474495067043212091440359041792405134612267403590481671595326026612424455862106708827353519762887888022155851173616161374807304986529913694590131215053479958735299115340938038449193112314386471631648152792991177868883935618221873609763846178071939238987617720582868331343239525447078593401257702501195553790537457032420472590675769618739078412288338626610701448122356571347767819568309928980998965356

n = 19158291688629226526711008139336827158999599685611972541344952402762544647161844938074344964937032956387449454544301891301554527718488987122119825264440122694210160113658275402320798103379856312670904182205336905041374944033554639437516897409032786349914734585653223210105214865682692944786311843005619739655356828376781351125541223147322995788264582252087117757571716827521118635633629498500822435736217880544816830888388131955060214506431377801306496162595449795671766316398442392520756041061590754382573917051690657742509903969921449839480521417219879476116267436223693335376478149577183595628751362187314273009063

k = 21

P = ZZ.from_bytes(pad[:-k] + b"\x00" * k, byteorder="big")

R.<x> = PolynomialRing(Zmod(n))

f = (P + x)^3 - c

X = 2^(8 * k)

print("X:", X)

roots = f.small_roots(X=X, beta=1)

x = roots[0]
print("x =", x)
```
Eseguendo il codice su **SageMathCell**, `small_roots()` trova una radice e il valore ottenuto per `x` è:

<img src="x.png">

$$
x_0 =
54427029240430677669197018986466041917149090520958.
$$

Ho recuperato i 21 byte incogniti di `M`.

### Recupero della flag

A questo punto, conoscendo `P` e la radice \(x_0\), posso ricostruire il messaggio originale:

$$
M=P+x_0.
$$

Posso finalmente fare lo XOR tra `M` e `pad` per recuperare la flag:

```python
def xor(a, b):
    return bytes(i ^ j for i, j in zip(a, b))

x = 54427029240430677669197018986466041917149090520958

P = 5233653057528276895806238918036361689152224589866356295634535668714245493351074111575195538165959169838476020956000409617468809045483621947924487550460923856210192991974862186884713397381830990836363274745642336088874526823145116378233014436021527798230450103458337882779014051795253486843018944459122343546501738203200305264111432458633532176562916605990532226824311078370816965124196854827871638171437612159656714286882807344370622427636572363349945131890377702361934956001324248941074855323584305269755778857461829829552494412003837605955634133426166157256479208013019244911660360664882405588126438176185273810944

pad = bytes.fromhex("29756172065f091807f2acec1d0aac83cf5ff900a3c9e52fac14b73426102dab0580c3b65459f95dd763f209584412529f5503dd3b7c1663c04efe37de6940d34f63f3523638d293b9a0b73c7e0da78897fe99b2c623513107f8810dadbcfdc2e2593b099ee5496357b3c47cb058355fe0610c0bf31012b2ba229f9f69f9ac4e469facad3cc445977799e545d7f071f32590eec14c3872d17d59bea1d565019ce7978f5f6033069645d69a138b1d761ff9d99c2b3225749ef0c81db5ad356fb4ab20f32b1cf951ae0a141cae2c4290ca81ab94fda80408ee10018471ffd765582ea720da81aa98e00c49c37649f1142d095a46ce5937d2bc4e2d31c149e3c803"
)

M = P + x

M_bytes = M.to_bytes(256, byteorder="big")

flag = xor(M_bytes, pad).lstrip(b"\x00")
print(flag)
```

Eseguendolo ci restituisce la flag:

<img src="flag.png">

---

## Flag
```
Star{cU1vreSmiTh_F2W}
```
