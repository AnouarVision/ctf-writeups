# Histogit

**Competition:** StarHackademINT 2026 <br>
**Category:** Osint

<img src="challenge.png">

---

## Solution

The classic mistake of pushing the `.env` file without properly configuring `.gitignore`.

First, I look for the username of the challenge creator:

<img src="search.png">

I find a repository linked to their personal README. Looking at the profile, I notice they only have two repositories:

<img src="repositories.png">

Checking the repository, I do not find any `.env`, so they probably remembered about `.gitignore` only later.

At this point, I go directly to inspect the commit history. And that is exactly where I find the flag:

<img src="flag.png">

---

## Flag

```
Star{F0UIIEZ_D@N5_L0G5}
```