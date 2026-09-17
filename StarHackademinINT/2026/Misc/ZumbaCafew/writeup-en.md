# Zumba;Cafew

**Competition:** StarHackademINT 2026 <br>
**Category:** Misc

<img src="challenge.png">

---

## Solution

The challenge tells us that, during the carnival, we are listening to music whose words seem meaningless but that contains a hidden message.

I would say that one important clue is precisely the reference to the music and the fact that from second fifteen onward something changes in the sound. This, together with the theme **"hidden message"**, suggests analyzing the **frequency spectrum** using a **spectrogram**.

To do that, I used **Audio Spectrum Analyzer** ([spectrum.utils.com](https://spectrum.utils.com/)), loading the wav file.

<img src="flag.png">

However, by setting the display to a linear scale instead of logarithmic, the hidden message becomes clearly visible.

---

## Flag

```
Star{Bande_Désorganisée}
```