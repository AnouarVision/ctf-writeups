# Stegartifice 1/3

**Competition:** StarHackademINT 2026 <br>
**Category:** Misc

<img src="challenge.png">

---

## Solution

The challenge gives us a PNG file. Since this is a **steganography** challenge, one of the first analyses we can do is inspecting the image's **bit planes**, i.e. the individual bit planes that make up the pixels.

To do this, we can use **[StegOnline](https://georgeom.net/StegOnline/upload)**. We upload the image to StegOnline and check the Bitplanes section.

Analyzing the different bit planes:

<img src="flag.png">

Found. In this case, the flag was hidden in the least significant bits (LSB) of the red channel of the image.

---

## Flag

```
Star{Les_Splendides_Bombes}
```