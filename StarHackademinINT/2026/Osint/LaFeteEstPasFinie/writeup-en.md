# La fête est pas finie

**Competition:** StarHackademINT 2026 <br>
**Category:** Osint

<img src="challenge.png">

---

## Solution

The challenge provides a **ZIP containing four images** showing amusement parks frequented by Steeve during his childhood. The goal is to identify the names of the four parks.

To recognize the attractions in the images, I use **Google Lens**, performing a separate search for each of the four photos.

### First image

For the first image, I use Google Lens:

<img src="first_part_flag.png">

The attraction is at **Disneyland Paris**.

### Second image

I proceed the same way with the second image:

<img src="second_part_flag.png">

The park is **Puy du Fou**, located in Les Épesses, in the Vendée region, still in France.

### Third image

For the third image:

<img src="third_part_flag.png">

It is **Parc Astérix**, located in Plailly, near Paris.

### Fourth image

Finally, I analyze the fourth image:

<img src="fourth_part_flag.png">

It corresponds to **Futuroscope**, a park located near Poitiers in the Nouvelle-Aquitaine region of France.

---

## Flag

```
Star{disneyland_paris_puy_du_fou_parc_astérix_futuroscope}
```