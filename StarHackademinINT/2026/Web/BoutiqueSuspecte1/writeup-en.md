# Boutique Suspecte 1/2

**Competition:** StarHackademINT 2026 <br>
**Category:** Web

<img src="challenge.png">

---

## Solution

<img src="millibelle.png">

The challenge tells us that a **secret costume** is hidden inside this e-commerce site and that we will have to buy it to obtain the flag.

At first, we only have 1 €, while the three visible products have much higher prices. The first thing that came to mind was to try to manipulate the price sent to the server during purchase. If I had managed to buy the products for free, I could have checked whether one of them contained the flag, or whether buying all three would unlock some special behavior.

To analyze the HTTP requests, I used **Burp Suite**. I will show the test performed on the most expensive product, although I should mention that this route will not directly reveal the flag.

The purchase request contains two client-controlled parameters:

id_produit=3&prix=200000.0

<img src="burpPost.png">

So I tried modifying `prix` and setting it to 0.

In this way, the server still accepts the transaction and we can purchase the product without spending any money.

<img src="pay.png">

However, the purchase does not return either the flag or any special behavior. Trying the same technique with the other two products gives the same result.

At this point, I focus on the **search bar**, which is particularly interesting.

Normally, when searching for a product name, the backend may execute a SQL query based on a `LIKE`, for example:

```SQL
SELECT * FROM products
WHERE name LIKE '%<q>%';
```

Since this is an easy challenge, I assumed the user's input was not handled through a **prepared statement** and that it was possible to insert SQL code directly into the `q` parameter.

To verify this hypothesis, we can first insert a simple apostrophe:

'

This triggers a **500 Internal Server Error**, a behavior consistent with input interfering with a SQL query.

So we can try SQL injection:

```SQL
' OR 1=1 -- -
```

The idea is to close the SQL string with ', add a condition that is always true via `OR 1=1`, and then comment out the rest of the query with `--`.

As a result, because of the `OR`, the `WHERE` condition becomes true for all rows, regardless of the result of the `LIKE`.

<img src="sql_injection.png">

And here is the result. In addition to the three products normally visible, a fourth hidden product appears.

I can therefore reach it directly via: https://boutique-suspecte.challenges.hackademint.org/produit/98715686129

Without this SQL injection, finding the ID `98715686129` through simple enumeration of the endpoints would have taken forever.

So I repeat the purchase of the **Couronne Royale** via Burp Suite, modifying `prix` to 0 if necessary and forwarding the request.

<img src="burp_flag.png">

The transaction succeeds, and this time the server recognizes the purchase of the secret product and returns the flag:

<img src="flag.png">

---

## Flag

```
Star{ca@Rnav@l_r0y@l}
```