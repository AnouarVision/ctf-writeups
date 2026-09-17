# Lettre interceptée

**Competition:** StarHackademINT 2026 <br>
**Category:** Crypto

<img src="challenge.png">

---

## Solution

The challenge gives us two files: one encrypted and one decrypted. I start by analyzing the decrypted one:

```
Cher Mr Super Secret Gorfou,

Ceci est le tout premier message que je vous envoie.
J’ai cru comprendre que vous souhaitiez entrer en contact avec moi pour obtenir certaines informations sensibles.
Je ne sais pas encore exactement ce que vous attendez de moi, mais je suppose que cela concerne le fameux drapeau dont on parle depuis quelque temps.

Avant de pouvoir vous le transmettre, je dois toutefois m’assurer que notre correspondance soit correctement protégée.
Si notre échange n’est pas suffisamment sécurisé, je mettrai en place un chiffrement supplémentaire, un chiffrement Vigenère.
Cela nous permettra de continuer sans prendre de risques inutiles.

Je dois également envisager la possibilité que nos communications soient surveillées ou même interceptées.
Si jamais je soupçonne que quelqu’un a réussi à les déchiffrer, je n’hésiterai pas à modifier entièrement ma méthode de chiffrement pour compliquer davantage la tâche des indésirables.
C’est seulement dans ces conditions que je pourrai vous envoyer, en toute confiance, le drapeau que vous cherchez tant.

Je vous réécrirai très bientôt pour confirmer que tout est en ordre.

Bonne journée.
```

Right away, the plaintext reveals a crucial clue: it explicitly mentions a **Vigenère cipher**.

I know which algorithm was used, but the most important part is missing: the **key**.

Now let’s look at the encrypted text:

```
Voib Qp Amilz Jxafrx Rcelua,

Dwqzn qirolre, nc dgnz mtkgg n rziikga bnma ms jsnywemtzw gvbix cqueyur.
Ikzum jbrg, di ilyh ilnag cwll rfnrdarzzxf ki dds psnz edxcvvblh uxnivw ws qkhau.
Dshb hlsncibix ka-wlajhsg yi ofnvkgv yyr ecow voibgfqws aiem :

Qhnv{Vbbcoth_xeec_cz_e_flwceem_etrmj_xlqecahvut_cfiora_wh_gxyxkml_kslla}
Thlgrvgsm-rk gwmg yj dfyl nvkrbm hkblvgas rx ys yk jowcptdst e ilvcslvw.
Cl xixdsei punrksfvx ixim eolvdmp ymx, tmdx qw pi xsfygmf aizkzy wxjybmqm, ae ymjmc dbwdwork wv’qp fxwn pn web hca qxbf zgbwfgcsgy.
Yo ump rcocx el gkw, hm vxczrb kcqmqwrx atf vshesfpx mssw ji exapfwc rr gswslxknmrg dhcpbzio tmcj gva wnrieid qbssaoqgncwirl.

Qi fssa lblvukyw vrqcesk xbxmqnayrm ki ve qcaml lvl mdrvlhvuty.

Cwran xiykuio.
```

The beginning and the end of the encrypted text keep the same length as the original text. I can therefore compare character by character the plaintext and the ciphertext.

Plaintext: `C h e r  M r   S u p e r   S e c r e t   G o r f o u`
Ciphertext: `V o i b   Q p   A m i l z   J x a f r x   R c e l u a`

For a **Vigenère cipher**, knowing the plaintext character and the ciphertext character, I can recover the key character with:

$$
\text{key} = (\text{ciphertext} - \text{plaintext}) \bmod 26
$$

Using the numbering from `0` to `25`, we have `C = 2` and `V = 21`.

So:

$$
(21 - 2) \bmod 26 = 19
$$

The value `19` corresponds to the letter `T`.

Repeating the same process for the following characters, I get the key:

`
THEKEYISTHIRTYONELONGGG
`

This is not enough yet, because the challenge explicitly tells us that **the key length is 31 characters**.

The closing part:
Plaintext: `B  o  n  n  e     j  o  u  r  n  e  e`
Ciphertext: `C  w  r  a  n     x  i  y  k  u  i  o`

The key is **BIENJOUETHEK**

But `THEK` exceeds the expected length, so it must be truncated.

The final key is:

```
THEKEYISTHIRTYONELONGGGBIENJOUE
```

By inserting this key into **CyberChef** using the **Vigenère Decode** operation, I can finally decrypt the message and recover the flag:

<img src="flag.png">

---

## Flag

```
Star{Knowing_part_of_a_message_makes_encryption_weaker_in_certain_cases}
```