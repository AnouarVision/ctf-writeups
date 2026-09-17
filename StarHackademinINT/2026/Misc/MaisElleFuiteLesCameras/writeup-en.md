# Mais elle fuit(e) les caméras

**Competition:** StarHackademINT 2026 <br>
**Category:** Misc

<img src="challenge.png">

---

## Solution

<img src="cameras.png">

The PDF contains two stills taken by camera **C17-Bat U4 RDC**. Even from the reference to **MAISEL**, I suspected that the camera was located in one of the residential pavilions of the facility, marked by codes such as U1, U2, U3, U4, and U5.

It is not relevant to the challenge, but it was pure curiosity.

Looking at the PDF at first glance, we notice that almost half of the person's body is covered by a large smiling emoji. I thought the mistake was precisely in the way it had been inserted, probably as an overlay layer rather than being embedded directly in the image.

To verify this hypothesis, I used **Files Editor** (https://files-editor.com/it). After uploading the PDF and selecting **Edit PDF**, I could click the emoji and drag it, because it was recognized as a separate object inside the document.

By moving the emoji, I could reveal the part of the image that had been hidden.

<img src="flag.png">

And yes, it appears we are looking at a pretty girl. Congratulations on the outfit choice as well.

---

## Flag

```
Star{You_l053}
```