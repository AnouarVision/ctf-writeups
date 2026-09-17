# Apprivoiser le Renard

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

<img src="home_renard.png">

La challenge è divisa in 4 parti.

### 1. Prima parte

<img src="part_1.png">

La prima parte è **La machine à cookies**. Appena entriamo nella pagina notiamo un rettangolo rosso con la scritta **"Interdit aux renards"**.

La prima cosa che pensato è quello di ispezionare il codice della pagina tramite gli strumenti per sviluppatori di Firefox. Nella scheda **Analisi pagina** notiamo che dietro al messaggio è presente un form.

Ottimo, tuttavia ci manca ancora la logica che gestisce questo form. A quale endpoint viene inviato il valore? Controlliamo quindi il file `cookiesMachine.js`.

Mhhh, il codice è chiaramente offuscato. Tuttavia, osservando la funzione bakeCookie, riusciamo comunque a capire alcuni elementi interessanti.

```Javascript
function _0x33ca() {
  const _0x481317 = [
    "3121461cOhTHV",
    "2hQXXkj",
    "1381092PbqLJr",
    "1730097gTQdvQ",
    "getElementById",
    "application/json",
    "speech-bubble-cross",
    "188028vjONXi",
    "text",
    "addEventListener",
    "forbidden-sign",
    "POST",
    "112hUVaET",
    "10339160CiZxGC",
    "then",
    "fadeOut",
    "submit-bake",
    "stringify",
    "1956rSbxvX",
    "fadeIn",
    "click",
    "cookie-number",
    "log",
    "value",
    "123254LCkAEn",
    "#speech-bubble",
    "7505TKAaiG",
  ];
  _0x33ca = function () {
    return _0x481317;
  };
  return _0x33ca();
}
const _0x3bfae5 = _0x5dd9;
function _0x5dd9(_0xaacc1, _0x28a3d8) {
  const _0x33ca48 = _0x33ca();
  return (
    (_0x5dd9 = function (_0x5dd9ad, _0x286020) {
      _0x5dd9ad = _0x5dd9ad - 0x7c;
      let _0x17ede4 = _0x33ca48[_0x5dd9ad];
      return _0x17ede4;
    }),
    _0x5dd9(_0xaacc1, _0x28a3d8)
  );
}
(function (_0x55b070, _0x3a0446) {
  const _0x27f406 = _0x5dd9,
    _0x564d2a = _0x55b070();
  while (!![]) {
    try {
      const _0x2d3f41 =
        (-parseInt(_0x27f406(0x83)) / 0x1) * (parseInt(_0x27f406(0x87)) / 0x2) +
        parseInt(_0x27f406(0x89)) / 0x3 +
        -parseInt(_0x27f406(0x88)) / 0x4 +
        (parseInt(_0x27f406(0x85)) / 0x5) * (parseInt(_0x27f406(0x7d)) / 0x6) +
        parseInt(_0x27f406(0x86)) / 0x7 +
        (-parseInt(_0x27f406(0x92)) / 0x8) *
          (-parseInt(_0x27f406(0x8d)) / 0x9) +
        -parseInt(_0x27f406(0x93)) / 0xa;
      if (_0x2d3f41 === _0x3a0446) break;
      else _0x564d2a["push"](_0x564d2a["shift"]());
    } catch (_0x18f711) {
      _0x564d2a["push"](_0x564d2a["shift"]());
    }
  }
})(_0x33ca, 0x49ba9);
var bubble_timer;
const bakeCookie = async (_0x3303ec) => {
  const _0x11d5aa = _0x5dd9;
  if (!document[_0x11d5aa(0x8a)](_0x11d5aa(0x90)))
    try {
      const _0x4b8686 = await fetch("/bake-cookies", {
        method: _0x11d5aa(0x91),
        headers: { "Content-Type": _0x11d5aa(0x8b) },
        body: JSON[_0x11d5aa(0x7c)]({ number: _0x3303ec }),
      });
      if (_0x4b8686["ok"]) {
        const _0x47b054 = _0x4b8686[_0x11d5aa(0x8e)]();
        _0x47b054[_0x11d5aa(0x94)]((_0x19152f) => {
          const _0x36d275 = _0x11d5aa;
          clearTimeout(bubble_timer),
            $("#speech-bubble-text")[_0x36d275(0x8e)](_0x19152f),
            $("#speech-bubble")[_0x36d275(0x7e)](),
            (bubble_timer = setTimeout(() => {
              const _0x3019bb = _0x36d275;
              $("#speech-bubble")[_0x3019bb(0x95)]();
            }, 0x1b58));
        });
      }
    } catch (_0x5c6415) {
      console[_0x11d5aa(0x81)](_0x5c6415);
    }
};
document[_0x3bfae5(0x8a)](_0x3bfae5(0x96))[_0x3bfae5(0x8f)](
  "click",
  (_0x2137ab) => {
    const _0x40b360 = _0x3bfae5;
    bakeCookie(document[_0x40b360(0x8a)](_0x40b360(0x80))[_0x40b360(0x82)]);
  }
),
  document[_0x3bfae5(0x8a)](_0x3bfae5(0x8c))[_0x3bfae5(0x8f)](
    _0x3bfae5(0x7f),
    (_0x1894ca) => {
      const _0x23085e = _0x3bfae5;
      clearTimeout(bubble_timer), $(_0x23085e(0x84))[_0x23085e(0x95)]();
    }
  );
```

In particolare troviamo una richiesta HTTP verso:

``` Javascript
const _0x4b8686 = await fetch("/bake-cookies", {
        method: _0x11d5aa(0x91),
        headers: { "Content-Type": _0x11d5aa(0x8b) },
        body: JSON[_0x11d5aa(0x7c)]({ number: _0x3303ec }),
      });
```

Quindi sappiamo già che il valore viene inviato all'endpoint: `/bake-cookies` ma dobbiamo capire a quali valori corrispondono le chiamate come `_0x11d5aa(0x91)`.

L'array contiene infatti diverse stringhe utilizzate dal programma. Ad esempio, nell'array originale possiamo individuare:

- application/json alla posizione 5;
- POST alla posizione 11;
- cookie-number alla posizione 21;
- value alla posizione 23;
- submit-bake alla posizione 16.

Perà c'è un dettaglio importante: l'array viene successivamente ruotato dall'IIFE iniziale tramite:

```Javascript
_0x564d2a.push(_0x564d2a.shift());
```
Per questo motivo gli indici che vediamo nelle chiamate _0x11d5aa(...) non corrispondono direttamente alle posizioni dell'array originale.

A questo punto possiamo utilizzare il debugger di Firefox per ricostruire il mapping.

Prima di farlo, però, per curiosità ho notato un comportamento interessante della pagina.

Il blocco:

```html
<div class="sign" id="forbidden-sign">
  <h3>Interdit aux renards</h3>
</div>
```

sembra essere proprio ciò che impedisce di utilizzare normalmente il form. Rimuovendolo direttamente dagli strumenti per sviluppatori e facendo un refresh, il form appare finalmente utilizzabile (basta togliere anche disabled nell'input).

A questo punto provo a inviare il valore 0.

Il backend risponde: "Mouais, ils sont où mes cookies ?"

Questo ci conferma che esiste un controllo **lato server** sul valore inviato.

La pagina, inoltre, ci suggerisce il valore corretto mostrando il numero 4. Proviamo quindi a inviare 4 e otteniamo la flag.

A questo punto potremmo fermarci, ma sarebbe troppo semplice. La cosa interessante è capire **perché** il JavaScript impediva inizialmente di utilizzare il form e quale sia esattamente la logica nascosta dall'offuscamento.

Inseriamo quindi un breakpoint nella funzione bakeCookie, precisamente sulla riga:

```Javascript
const _0x4b8686 = await fetch("/bake-cookies", {
```

Rimuoviamo nuovamente dal DOM il nodo HTML che contiene il messaggio:

```html
<div class="sign" id="forbidden-sign">
  <h3>Interdit aux renards</h3> </div>
<img src="breakpoint.png">
```

Dopo aver ricaricato la pagina e inviato il valore 0, il debugger si ferma sul breakpoint.

A questo punto possiamo utilizzare Entra (F11) per seguire l'esecuzione passo dopo passo.

<img src="breakpoint.png">

Inserendo _0x11d5aa(145) nella console dato che ora _0x11d5aa è nello scope visibile in quel punto, la console la valuta.

<img src="post.png">

Ottimo, abbiamo quindi confermato il mapping e scoperto che _0x11d5aa(145) corrisponde a POST.

Possiamo quindi continuare a risolvere progressivamente i vari indici e ricostruire il comportamento originale dello script, eliminando l'offuscamento e sostituendo le chiamate _0x11d5aa(...) con le relative stringhe.

Offuscato era questo il controllo che dava più fastidio:

```Javascript
if (!document.getElementById("forbidden-sign"))
```

Finché `forbidden-sign` è presente nel DOM, la richiesta a **/bake-cookies** non viene nemmeno eseguita. Rimuovendo quell'elemento possiamo quindi bypassare il blocco lato client e raggiungere direttamente l'endpoint.

<img src="flag.png">

### 2. Seconda parte

<img src="second_part.png">

La prima cosa da fare è ispezionare la pagina. Notiamo subito uno script interessante contenente un array di ingredienti, la maggior parte dei quali appare come una stringa casuale e quindi probabilmente offuscata.

```html
<script>
  // Aucun renard ne trouvera jamais cette liste !
  var liste_des_ingredients = [
    "3reP4ehY89",
    "5gFdes3_i$Ll+",
    "56B4rstt5wx",
    "yzABeçàQG?",
    "I_QLM",
    "Sucres!",
    "OuiXpu@#?!",
    "àéösale",
  ];
</script>

<script src="../static/script/cookiesTransform.js"></script>
```

A questo punto andiamo a vedere cosa fa cookiesTransform.js:

```Javascript
var o_0 = {};

o_0.isOdd = function (thing, normal) {
  return thing !== normal;
};

o_0.isANinja = function (element) {
  return element.style.visibility === "hidden";
};

const addSugar = (bowl) => {
  let res;
  let bowlNew = bowl;
  bowlNew.forEach((arr) => {
    arr += "sugar";
  });

  res = bowlNew.join("");
  return res;
};

o_0.isNot = function (thing) {
  return thing === "not";
};

const mix = (ingredients) => {
  let mixResult = "";
  ingredients.forEach((element) => {
    mixResult += element;
  });
  return mixResult;
};

const bakeCookies = (ingredients) => {
  let cookie;
  cookie = mix(ingredients);
  cookie = shake(cookie);
  cookie = addSugar(cookie);
  cookie = heat(cookie);
  cookie = present(cookie);
  return cookie;
};

o_0.whatIsThis = function (thing) {
  return "I don't know";
};

const heat = (prep) => {
  let isRenard = true;
  let heated = "";
  for (let index = 0; index < prep.length; index = index + 3) {
    heated += prep[index];
  }

  heated = heated.slice(0, 12);

  if (isRenard) {
    heated = "Ha ha, tout a brûlé au four. Tu n'auras rien méchant Renard !";
  }

  return heated;
};

o_0.isMagical = function (thing) {
  thing *= 0;
  if (!thing) {
    return true;
  }
  return false;
};

o_0.isOver9000 = function (value) {
  return value > 9000;
};

o_0.isNegative = function (thing) {
  var terms = ["sad", "bad", "angry", "negative", "emo"];
  if (thing.length) {
    for (var i = 0; i < terms.length; i += 1) {
      if (thing.indexOf(terms[i]) >= 0) {
        return true;
      }
    }
    return false;
  }
  if (thing < 0) {
    return true;
  }
  return false;
};

o_0.undefined = function () {
  return undefined;
};

const shake = (prep) => {
  let res = ["", "", "", "", ""];
  let i;

  for (let index = 0; index < prep.length; index++) {
    i = index % 5;
    res[i] += prep[index];
  }

  return res;
};

const present = (preparation) => {
  return "Voici le cookie-flag : " + preparation;
};

```

Già a una prima analisi notiamo che molte funzioni, come isOdd, isANinja, isMagical, isNegative, isOver9000, whatIsThis e undefined, non vengono mai chiamate. Sono quindi sostanzialmente codice spazzatura inserito per confonderci e rendere più difficile la lettura dello script.

Le funzioni che ci interessano realmente sono quelle utilizzate all'interno di bakeCookies: `mix()`, `shake()` e `heat()`. Gli altri 2 in realtà no.

`mix()` concatena tutti gli ingredienti dell'array in un'unica stringa. Successivamente `shake()` prende la stringa e distribuisce i caratteri nei **5 indici dell'array `res`**, da `0` a `4`:

```javascript
i = index % 5;
res[i] += prep[index];
```

La funzione più interessante è però heat():

```javascript
const heat = (prep) => {
  let isRenard = true;
  let heated = "";

  for (let index = 0; index < prep.length; index = index + 3) {
    heated += prep[index];
  }

  heated = heated.slice(0, 12);

  if (isRenard) {
    heated =
      "Ha ha, tout a brûlé au four. Tu n'auras rien méchant Renard !";
  }

  return heated;
};
```

La funzione prende un carattere ogni 3 poi limita il risultato ai primi 12 caratteri, subito dopo come notate sovrascrive l'intero contenuto di heated. La variabile **isRenard** è infatti impostata direttamente a true quindi la condizione viene sempre eseguita.

Questo però non significa che il valore calcolato precedentemente sia inutile. Possiamo infatti utilizzare il debugger di Firefox per osservare il contenuto di heated prima che venga sovrascritto.

Basta inserire un breakpoint sulla riga:

```Javascript
heated = heated.slice(0, 12);
```

In questo modo l'esecuzione si interromperà dopo che heated è stato costruito e prima che venga sostituito dal messaggio dell' if.

A questo punto, dalla console del debugger possiamo eseguire:

```Javascript
bakeCookies(liste_des_ingredients)
```

Premendo Esegui, l'esecuzione viene interrotta dal breakpoint inserito precedentemente.

A questo punto possiamo osservare il valore della variabile **heated** direttamente nello scope locale del debugger oppure inserendola nella console.

<img src="breakpoint1.png">

Otteniamo così la seconda parte della flag:

```
3st_pr35Que_
```

### 3. Terza parte

<img src="challenge2.png">

Allora in questa parte di challenge entriamo nel campo dei cookie. Il testo ci dice che siamo stati accompagnati da una volpe, quindi un primo elemento interessante da controllare sono proprio i cookie utilizzati dalla pagina.

<img src="cookie.png">

Aprendo gli strumenti per sviluppatori e analizzando i cookie, troviamo quello chiamato **Auth**.

Il valore del cookie è codificato in Base64. Possiamo quindi provare a decodificarlo utilizzando CyberChef, uno strumento già visto precedentemente:

<img src="decode_base64.png">

Il risultato è: `True`

Non sembrano esserci ulteriori controlli lato server che impediscano di modificarne il valore.

Possiamo quindi provare a modificare il cookie, sostituendo il valore `True` con `False`. Una volta ottenuta la nuova stringa, la **codifichiamo nuovamente in Base64** così da poterla utilizzare come nuovo valore del cookie:

<img src="encode_base64.png">

A questo punto sostituiamo il vecchio valore del cookie Auth con quello appena ottenuto e ricarichiamo la pagina.

Il server interpreta quindi il nuovo valore e ci permette di accedere alla sezione precedentemente nascosta:

<img src="flag1.png">

Ottenuta la terza parte della flag:

```
1NvisIb1e_P0ur_
```

### 4. Quarta parte

<img src="challenge3.png">

La challenge ci suggerisce già cosa cercare: **gli header**.

Su network analizzando la risposta del server, troviamo infatti un **header personalizzato chiamato `flag`**, il cui valore contiene direttamente la quarta e ultima parte della flag.

<img src="flag3.png">

Il valore dell'header è:

```
l3s_YEuX_!}
```

---

## Flag

```
Star{L3s5enT1el_3st_pr35Que_1NvisIb1e_P0ur_l3s_YEuX_!}
```