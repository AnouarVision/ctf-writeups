# Lettre interceptée

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Crypto

<img src="challenge.png">

---

## Soluzione

La challenge ci fornisce due file: uno criptato e uno decriptato. Inizio analizzando quello decriptato:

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

Già dal testo in chiaro si può ottenere un'informazione fondamentale, viene esplicitamente menzionato un **chiffrement Vigenère**, ovvero un **cifrario di Vigenère**.

So che algoritmo è stato utilizzato ma manca la cosa più importante: la **chiave**.

Osserviamo ora il testo cifrato:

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

L'inizio e la fine mantengono del testo cifrato mantengono la lunghezza del testo originale. Posso quindi confrontare carattere per carattere il testo in chiaro e quello cifrato.


Chiaro: `C h e r  M r   S u p e r   S e c r e t   G o r f o u`
Cifrato: `V o i b   Q p   A m i l z   J x a f r x   R c e l u a`

Per il **cifrario di Vigenère**, conoscendo il carattere in chiaro e quello cifrato, posso ricavare il carattere della chiave con:

$$
\text{chiave} = (\text{cifrato} - \text{chiaro}) \bmod 26
$$

Utilizzando la numerazione da `0` a `25`, si ha `C = 2` e `V = 21`.

Calcolando quindi:

$$
(21 - 2) \bmod 26 = 19
$$

Il valore `19` corrisponde alla lettera `T`.

Ripetendo lo stesso procedimento per i caratteri successivi, si ottiene la chiave:

`
THEKEYISTHIRTYONELONGGG
`

Questo però non è ancora sufficiente. La challenge ci indica infatti che **la chiave ha una lunghezza di 31 caratteri.**

Quella di chiusura:
Chiaro:  `B  o  n  n  e     j  o  u  r  n  e  e`
Cifrato: `C  w  r  a  n     x  i  y  k  u  i  o`

La chiave è **BIENJOUETHEK**

Però `THEK` supera la lunghezza prevista quindi deve essere tagliato.

La chiave finale sarà questa:
```
THEKEYISTHIRTYONELONGGGBIENJOUE
```

Inserendo questa chiave in **CyberChef**, utilizzando l'operazione **Vigenère Decode**, posso finalmente decifrare il contenuto del messaggio e ottenere la flag:

<img src="flag.png">

---

## Flag

```
Star{Knowing_part_of_a_message_makes_encryption_weaker_in_certain_cases}
```