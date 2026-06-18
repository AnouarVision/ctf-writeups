# Doctor Es Langues

**Competition:** 404CTF 2026 <br>
**Category:** OSINT

<img src="doctoreslangues.png">

---

## Solution

### Analysis

We're given an image that corresponds to the profile banner of the person we're looking for. As a first step I run the `file` command to read any embedded EXIF metadata.

<img src="sadi.png">

The output reveals two interesting fields:
- `description`
- `manufacturer`

Both fields carry the same value, clearly indicating that the image is the Twitter banner of **SadiQuatrenot**.

### Finding the profile

I use a targeted dork to track down the right profile. Google doesn't index X anymore, but other search engines still do.

<img src="profileX.png">

Once on the profile, two key elements stand out in the posts:

- an image of **his CV**
- a link to **his personal blog**

<img src="post.png">

### Blog and CV analysis

The personal blog does host a CV, but no language appears at the "confirmé" level.

Scrolling through the posts, though, I spot something important: Sadi published a correction to a previous version of his CV.

<img src="correction.png">

That means the current version isn't the one we need.

### Recovering the old CV

The internet doesn't forget. I use the **Wayback Machine** to retrieve an earlier version of the blog.

<img src="wayback_machine.png">

The snapshots of interest are from May 7th and 8th. The May 19th version is the updated one (not useful), so I open the May 8th snapshot at 11:33.

<img src="flag.png">

The language listed at the "confirmé" level is Malay.

---

## Flag

```
404CTF{malais}
```