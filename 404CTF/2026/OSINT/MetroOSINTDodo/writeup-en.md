# Metro OSINT Dodo

**Competition:** 404CTF 2026 <br>
**Category:** OSINT

<img src="metroOSINTDodo.png">

---

## Solution

### Lost to a dumb oversight

Fair warning: I didn't solve this one. I'll walk through the full solution anyway, including exactly where I got stuck.

The first thing I did was check https://www.bonjour-ratp.fr/, the site that aggregates info on the Paris transit network. The goal was to figure out which lines stop at Châtelet.

<img src="stations_metro.png">

The relevant lines turn out to be 1, 4, 7, 11, and 14. Line 11 can be dropped immediately, Châtelet isn't an intermediate stop on that route.

<img src="ligne.png">

For each of the remaining lines I cross-referenced the maps, looking for station names tied to scientists, with Châtelet as an intermediate stop and a travel time of 11–12 minutes.

<img src="ligne1.png">
<img src="ligne4.png">
<img src="ligne7.png">
<img src="ligne14.png">

I tried several combinations, but nothing worked out. For example, Réaumur-Sébastopol → Raspail on line 4:

<img src="reaumur-raspail.png">

14 minutes, too long. Others I ruled out even earlier since they were clearly out of range. Jussieu → Cadet (line 7) is 14 minutes. Jussieu → Pierre-et-Marie-Curie is 12:

<img src="jussieu_pierre.png">

...but it doesn't go through Châtelet, so the condition isn't met.

At that point I got stuck and gave up.

Only after the challenge ended, reading other participants' writeups, did I find out that **Réaumur-Sébastopol → Montparnasse-Bienvenüe** is exactly 12 minutes and passes through Châtelet. I had ruled it out because "Bienvenüe" is an engineer's name, not a scientist's.

<img src="reaumur-montparnasse.png">

An engineer isn't a scientist: he doesn't discover the laws of the universe, he just bends them enough to keep bridges standing.

---

## Flag

```
404CTF{reaumur-sebastopol_montparnasse-bienvenue}
```