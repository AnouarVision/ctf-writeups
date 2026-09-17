# Baby Shark

**Competition:** StarHackademINT 2026 <br>
**Category:** Essential

<img src="challenge.png">

---

## Solution

We are given a capture file (`chall.pcap`). By inspecting it in Wireshark, we see that a TCP connection is established between two main hosts: **10.89.1.47** (port 41306) and **10.89.1.48** (port 67).

Analyzing the complete TCP session through the **Follow -> TCP Stream** feature in Wireshark, we get the following exchange of messages for each stream:

```text
[10.89.1.47:41306 -> 10.89.1.48:67]
Hi Baby shark! Are you enjoying the carnival ?

[10.89.1.48:67 -> 10.89.1.47:41306]
Hi Friend ! I am very much enjoying it! What's your favorite activity ?

[10.89.1.47:41306 -> 10.89.1.48:67]
I like putting masks on, and you ?

[10.89.1.48:67 -> 10.89.1.47:41306]
That's so cool ! I prefer decoding base 64 tho

[10.89.1.47:41306 -> 10.89.1.48:67]
That's awesome !! Can you try this ? VGhlIGZsYWcgaXMgdGhlIHRpbWUgb2YgdGhpcyBzZXF1ZW5jZQ==

[10.89.1.47:41306 -> 10.89.1.48:67]
Yes the answer is----
```

Decoding the message in Base64 gives this message:

<img src="secret_message.png">

Packet 42 is the one that interests us; the timestamp (the time elapsed since the start of the capture recording) is:

<img src="flag.png">

---

## Flag

```
Star{19.611834}
```