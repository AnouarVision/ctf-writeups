# Stegartifice 2/3

**Competition:** StarHackademINT 2026 <br>
**Category:** Misc

<img src="challenge.png">

---

## Solution

An image depicting a fireworks display is attached.

The first thing I do is perform a brief analysis:

<img src="analysis.png">

I do not notice anything unusual. Checking the different channels of the image via [StegOnline](https://www.georgeom.net/StegOnline/upload) also reveals nothing.

I also try `strings`, but I do not find anything special. At this point, I still do not have enough elements to continue the analysis.

After thinking about it, I notice an unusual detail in the challenge text. It specifies that the fireworks belong to **Bretagne Pyro**, visible during the carnival, and especially says:

> j'ai l'impression qu'il a réalisé des toutes petites modifications par rapport aux images que d'autres gens auraient pu prendre

This means that the image may have been modified compared to the original photograph taken by other people.

I therefore decide to search for the original image using **Google Lens**:

<img src="bretagne_pyro.png">

The search immediately returns the matching image. I download it and compare it with the one provided by the challenge.

To compare the two images, I use `compare`, a tool from the **ImageMagick** suite, whose documentation is available here: https://imagemagick.org/compare/

It compares two images **pixel by pixel** and generates an image highlighting the differences.

Opening `flag.png` will show the flag:

<img src="flag.png">

---

## Flag

```
Start{Galloudus_eo_XOR}
```