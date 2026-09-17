# Web 101

**Competition:** StarHackademINT 2026 <br>
**Category:** Web

<img src="challenge.png">

---

## Solution

<img src="web101.png">

The challenge tells us that a site has been prepared that can provide the flag only to the **organizers of the carnival**.

By analyzing the `main.js` file, we can reconstruct the logic used by the page:

```Javascript
document.getElementById("button").addEventListener("click", handleClick);


async function handleClick(){
    try {
        let pseudo = document.getElementById("input").value;
        if (pseudo === "organisateur"){
            document.getElementById("message").innerText = "Pas le droit de se faire passer pour un organisateur !!!"
            return
        }
        const r = await fetch("/api/", {
            method: "POST",
            body: JSON.stringify({"pseudo": pseudo}),
            headers: {
                "pseudo": pseudo,
                "Content-Type": "application/json"
            }
        })
        const js = await r.json()
        document.getElementById("message").innerText = js["reponse"];
    }
    catch {
        document.getElementById("message").innerText = "Pas le droit de modifier la page !"
    }
}
```

I immediately noticed an interesting check:

```Javascript
if (pseudo === "organisateur"){
    document.getElementById("message").innerText = "Pas le droit de se faire passer pour un organisateur !!!"
    return
}
```

If we enter `organisateur` in the input field and submit the form, the JavaScript blocks the request and shows the message.

However, this is only a **client-side** check. As seen in another web challenge, we cannot consider it a real security mechanism, because the JavaScript runs in our browser and can be bypassed easily.

We can therefore ignore the frontend check entirely and send the `POST` request directly to the `/api/` endpoint using `curl`:

<img src="flag.png">

Great, the server responds by giving us the flag.

---

## Flag

```
Star{m4St3r_0f_SSRF}
```