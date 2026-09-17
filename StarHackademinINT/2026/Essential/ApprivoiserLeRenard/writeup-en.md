# Apprivoiser le Renard

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

<img src="home_renard.png">

The challenge is divided into 4 parts.

### 1. First part

<img src="part_1.png">

The first part is **The cookie machine**. As soon as we enter the page, we notice a red rectangle with the text **"Interdit aux renards"**.

The first thing I thought was to inspect the page source via Firefox developer tools. In the **Page analysis** tab, we notice that behind the message there is a form.

Great, but we still lack the logic that handles this form. To which endpoint is the value sent? We therefore inspect the file `cookiesMachine.js`.

Hmm, the code is clearly obfuscated. However, by looking at the `bakeCookie` function, we can still understand some interesting elements.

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

In particular, we find an HTTP request to:

```Javascript
const _0x4b8686 = await fetch("/bake-cookies", {
        method: _0x11d5aa(0x91),
        headers: { "Content-Type": _0x11d5aa(0x8b) },
        body: JSON[_0x11d5aa(0x7c)]({ number: _0x3303ec }),
      });
```

So we already know that the value is sent to the endpoint: `/bake-cookies`, but we still need to understand which values correspond to calls like `_0x11d5aa(0x91)`.

The array contains several strings used by the program. For example, in the original array we can identify:

- application/json at position 5;
- POST at position 11;
- cookie-number at position 21;
- value at position 23;
- submit-bake at position 16.

There is an important detail: the array is later rotated by the initial IIFE using:

```Javascript
_0x564d2a.push(_0x564d2a.shift());
```

That is why the indices we see in calls like `_0x11d5aa(...)` do not directly match the original array positions.

At this point, we can use Firefox's debugger to reconstruct the mapping.

Before doing that, however, out of curiosity I noticed an interesting behavior in the page.

The block:

```html
<div class="sign" id="forbidden-sign">
  <h3>Interdit aux renards</h3>
</div>
```

looks exactly like what prevents the form from being used normally. Removing it directly from the developer tools and refreshing the page makes the form usable (just also remove `disabled` from the input).

At this point I try submitting the value 0.

The backend responds: "Mouais, ils sont où mes cookies ?"

This confirms that there is a **server-side** validation of the submitted value.

The page also suggests the correct value by displaying the number 4. So I try sending 4 and obtain the flag.

At this point we could stop, but that would be too easy. The interesting part is understanding **why** JavaScript initially blocked the form and what the hidden logic behind the obfuscation actually was.

So we insert a breakpoint in `bakeCookie`, specifically on the line:

```Javascript
const _0x4b8686 = await fetch("/bake-cookies", {
```

We remove the HTML node containing the message again from the DOM:

```html
<div class="sign" id="forbidden-sign">
  <h3>Interdit aux renards</h3>
</div>
```

After reloading the page and submitting the value 0, the debugger stops at the breakpoint.

At this point we can use Step Into (F11) to follow the execution step by step.

<img src="breakpoint.png">

By entering `_0x11d5aa(145)` in the console, since `_0x11d5aa` is now in scope at that point, the console evaluates it.

<img src="post.png">

Great, we have confirmed the mapping and discovered that `_0x11d5aa(145)` corresponds to `POST`.

We can continue resolving the other indices one by one and reconstruct the original behavior of the script, removing the obfuscation and replacing calls like `_0x11d5aa(...)` with their corresponding strings.

This was the annoying check that caused the problem:

```Javascript
if (!document.getElementById("forbidden-sign"))
```

As long as `forbidden-sign` is present in the DOM, the request to **/bake-cookies** is never executed. Removing that element allows us to bypass the client-side block and reach the endpoint directly.

<img src="flag.png">

### 2. Second part

<img src="second_part.png">

The first thing to do is inspect the page. We immediately notice an interesting script containing an array of ingredients; most of them look like random strings and are likely obfuscated.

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

At this point, we inspect `cookiesTransform.js`:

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

At a first glance, we notice that many functions, such as `isOdd`, `isANinja`, `isMagical`, `isNegative`, `isOver9000`, `whatIsThis`, and `undefined`, are never used. They are basically decoy code inserted to confuse us and make the script harder to read.

The functions that matter are the ones used inside `bakeCookies`: `mix()`, `shake()`, and `heat()`. The other two are irrelevant.

`mix()` concatenates all ingredients from the array into a single string. Then `shake()` takes the string and distributes its characters across the **5 indices of the `res` array**, from `0` to `4`:

```javascript
i = index % 5;
res[i] += prep[index];
```

The most interesting function is `heat()`:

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

The function takes every 3rd character, then truncates the result to the first 12 characters; immediately afterward, as you can see, it overwrites the entire value of `heated`.

The variable **isRenard** is set directly to `true`, so the condition always executes.

This, however, does not mean the previously computed value is useless. We can use Firefox’s debugger to observe the value of `heated` before it is overwritten.

We simply add a breakpoint on the line:

```Javascript
heated = heated.slice(0, 12);
```

This stops execution after `heated` has been constructed and before it is replaced by the message in the `if`.

At this point, from the debugger console we can run:

```Javascript
bakeCookies(liste_des_ingredients)
```

Pressing Execute triggers the breakpoint we placed earlier.

At this point, we can inspect the value of the local variable **heated** directly in the debugger scope or print it in the console.

<img src="breakpoint1.png">

This gives us the second part of the flag:

```
3st_pr35Que_
```

### 3. Third part

<img src="challenge2.png">

In this part of the challenge, we enter the world of cookies. The text tells us that we were accompanied by a fox, so an interesting first thing to inspect is the cookies used by the page.

<img src="cookie.png">

Opening the developer tools and inspecting the cookies, we find one called **Auth**.

The cookie value is Base64-encoded. We can therefore try decoding it with CyberChef, a tool we have already used before:

<img src="decode_base64.png">

The result is: `True`

There do not seem to be any further server-side checks preventing us from modifying it.

So we can try changing the cookie value from `True` to `False`. Once we have the new value, we **re-encode it in Base64** so we can use it as the new cookie value:

<img src="encode_base64.png">

We then replace the old `Auth` cookie value with the newly created one and reload the page.

The server interprets the new value and allows us to access the previously hidden section:

<img src="flag1.png">

This gives us the third part of the flag:

```
1NvisIb1e_P0ur_
```

### 4. Fourth part

<img src="challenge3.png">

The challenge already hints at what to look for: **headers**.

Looking at the network response, we find a custom header named `flag`, whose value directly contains the fourth and final part of the flag.

<img src="flag3.png">

The header value is:

```
l3s_YEuX_!}
```

---

## Flag

```
Star{L3s5enT1el_3st_pr35Que_1NvisIb1e_P0ur_l3s_YEuX_!}
```