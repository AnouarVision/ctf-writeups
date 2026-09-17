# SéCuivrisé

**Competition:** StarHackademINT 2026 <br>
**Category:** Crypto

<img src="challenge.png">

---

## Solution

Reading the challenge text, one of the first things that caught my attention was: `e = 3`.

Since this is clearly an **RSA** implementation, such a very small public exponent is an immediate potential weakness.

To study the main attacks against RSA, a paper I found particularly useful is **Twenty Years of Attacks on the RSA Cryptosystem**. It is fairly short but very dense, and it is also used as teaching material at MIT:
https://paperswelove.org/papers/twenty-years-of-attacks-on-the-rsa-cryptosystem-3db9105b/

Here is the PDF to read the full content:
https://crypto.stanford.edu/~dabo/papers/RSA-survey.pdf

The part that interests me in this challenge is the section on **low public exponent** attacks, i.e. when the public exponent `e` is small:

<img src="low_public_exponent.png">

But how can I exploit this situation?

Going back to the challenge itself, I analyze the code:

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

This is the output file: <a href="output.txt">output.txt</a>

We are given the **pad** in hexadecimal in cleartext, the **ciphertext** (`ct`), the **RSA modulus** (`n`), the public exponent (`e` = 3), and the **flag** even though it is incomplete by 21 bytes.

It would have been very simple if I had also had `to_cipher` in cleartext; I would simply have needed to XOR `to_cipher` and `pad` to recover the flag directly.

I will denote by `M` the integer corresponding to `to_cipher`. RSA gives us only:

$$
ct \equiv M^e \pmod n
$$

with:

$$
e=3.
$$

At this point, I might think of simply calculating the **cube root of ct** to recover `M`.

Unfortunately, it is not that simple.

The cube-root attack works when:

$$
M^3 < n.
$$

In that case, no modulo reduction occurs, so:

$$
ct = M^3
$$

and I can simply compute:

$$
M = \sqrt[3]{ct}.
$$

Here, however, `M` has length 256 bytes while `n` is the product of two 1024-bit primes, so it is a number of about 2048 bits.

Therefore:

$$
M^3 \gg n
$$

and RSA encryption performs modulo reduction:

$$
ct = M^3 \bmod n.
$$

I cannot recover `M` with a normal integer cube root.

The situation is much more interesting because I know almost all of `M`.

Also, the flag is preceded by:

```py
b"\x00" * (len(pad) - len(flag))
```

so:

\[
\text{to\_cipher}
=
\underbrace{\text{pad}_{0..234}}_{\text{235 random bytes}}
\;\|\;
\underbrace{\text{flag} \oplus \text{pad}_{235..255}}_{\text{21 bytes}}
\]

Thus, after XORing with the pad, the first bytes of `to_cipher` are simply equal to the corresponding bytes of the pad.

The only unknown part is the portion corresponding to the flag bytes.

I can write:

$$
M = P + x
$$

where `P` is the **known part** of `M`, obtained from the pad by zeroing the last bytes, and `x` is the **unknown part**, containing the last bytes of the flag.

$$
|x| \leq 21 \text{ bytes}.
$$

This is exactly the situation where I can apply **Coppersmith**.

The **Coppersmith theorem** allows one to find small integer roots of a modular polynomial.

For a monic polynomial \(f(x) \in \mathbb{Z}_n[x]\) of degree \(\delta\), we can find roots \(x_0\) such that:

$$
f(x_0) \equiv 0 \pmod n
$$

when the root is sufficiently small; for the standard univariate case, the theoretical bound (which follows directly from lattice theory, LLL) is:

$$
|x_0| < n^{1/\delta}.
$$

In my case, the polynomial has degree:

$$
\delta = 3.
$$

Since `n` is a modulus of about 2048 bits:

$$
n^{1/3} \approx 2^{2048/3}
\approx 2^{682.67}.
$$

In bytes:

$$
\frac{682.67}{8} \approx 85.3 \text{ bytes}.
$$

So the theoretical bound is about 85 bytes for the unknown root `x`.

I actually only have:

$$
21 \text{ bytes} = 168 \text{ bits}
$$

of unknown information.

Indeed:

$$
2^{168} \ll 2^{682.67}.
$$

This is well within the theoretical limit required by Coppersmith.

### Building the polynomial

Starting from the RSA equation:

$$
ct \equiv M^3 \pmod n.
$$

Substituting:

$$
M = P + x
$$

I get:

$$
ct \equiv (P+x)^3 \pmod n.
$$

I can therefore build the polynomial:

$$
f(x)=(P+x)^3-ct.
$$

The root I am looking for is precisely the unknown value `x`, because:

$$
f(x) \equiv 0 \pmod n.
$$

In **Sage** I can construct the polynomial and apply `small_roots()`, still using the fact that `x` is small enough relative to `n`:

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

Running this code on **SageMathCell**, `small_roots()` finds a root and the value obtained for `x` is:

<img src="x.png">

$$
x_0 =
54427029240430677669197018986466041917149090520958.
$$

I recovered the 21 unknown bytes of `M`.

### Recovering the flag

At this point, knowing `P` and the root \(x_0\), I can reconstruct the original message:

$$
M = P + x_0.
$$

I can finally XOR `M` and `pad` to recover the flag:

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

Running it returns the flag:

<img src="flag.png">

---

## Flag
```
Star{cU1vreSmiTh_F2W}
```