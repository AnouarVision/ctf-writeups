# Linux Hackademy : Fichier Caché

**Competizione:** StarHackademINT 2026 <br>
**Categoria:** Essential

<img src="challenge.png">

---

## Soluzione

La challenge ci informa che sono stati nascosti alcuni file. Provando a elencare il contenuto della directory con il comando `ls` non viene visualizzato alcun file.

La parola **"nascosti"** rappresenta un indizio: in Linux, infatti, i file nascosti sono caratterizzati da un punto (`.`) all'inizio del nome e, per impostazione predefinita, non vengono mostrati dal comando `ls`.

Per visualizzarli possiamo quindi utilizzare `ls -la`:

```bash
ls -la
```

In questo caso, l'opzione **`-a`** è quella che ci interessa, poiché permette di visualizzare **tutti i file**, inclusi quelli nascosti.


```bash
ls -la
```


<img src="flag.png">

---

## Flag
```
Star{H0_nO_17_W@s_s0o0o0_w311_H1D3n_bUt_I_f0und_17}
```