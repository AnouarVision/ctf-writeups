<p align="center">
  <img src="assets/banner.svg" alt="CTF Writeups" width="900"/><br><br>
  <img src="https://img.shields.io/badge/language-EN%20%7C%20IT-blue?style=flat-square" alt="Languages"/>
  <img src="https://img.shields.io/badge/status-active-brightgreen?style=flat-square" alt="Status"/>
</p>

<p align="center">
  <strong>A growing collection of CTF writeups from competitions around the world.</strong><br>
  Each writeup walks through the thought process and solution step by step.
</p>

---


## Competitions
### CryptoHack
<details>
<summary><b>Introduction</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Great Snakes  | Run & inspect Python script              | [EN](CryptoHack/Introduction/GreatSnakes/writeup-en.md) · [IT](CryptoHack/Introduction/GreatSnakes/writeup-it.md) |
| 02 | Network Attacks      | Interact with remote socket using JSON (pwntools)             | [EN](CryptoHack/Introduction/NetworkAttacks/writeup-en.md) · [IT](CryptoHack/Introduction/NetworkAttacks/writeup-it.md) |
</details>
<details>
<summary><b>Challenges</b></summary>
<details>
<summary><b>Encoding</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | ASCII  | Convert ASCII codes to characters (ord/chr) script              | [EN](CryptoHack/General/Encoding/ASCII/writeup-en.md) · [IT](CryptoHack/General/Encoding/ASCII/writeup-it.md) |
| 02 | Hex     | Decode hex string to bytes and ASCII             | [EN](CryptoHack/General/Encoding/Hex/writeup-en.md) · [IT](CryptoHack/General/Encoding/Hex/writeup-it.md) |
| 03 | Base64     | Base64 decode to bytes and ASCII             | [EN](CryptoHack/General/Encoding/Base64/writeup-en.md) · [IT](CryptoHack/General/Encoding/Base64/writeup-it.md) |
| 04 | Bytes and Big Integers    | Convert between bytes, integers and hex (bigint)             | [EN](CryptoHack/General/Encoding/BytesAndBigIntegers/writeup-en.md) · [IT](CryptoHack/General/Encoding/BytesAndBigIntegers/writeup-it.md) |
| 05 | Encoding Challenge    | Multi‑step decoding (hex → bytes → base64 → etc.)            | [EN](CryptoHack/General/Encoding/EncodingChallenge/writeup-en.md) · [IT](CryptoHack/General/Encoding/EncodingChallenge/writeup-it.md) |
</details>
<details>
<summary><b>XOR</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | XOR Starter  | XOR each ASCII character with single‑byte key (ord/chr)              | [EN](CryptoHack/General/XOR/XORStarter/writeup-en.md) · [IT](CryptoHack/General/XOR/XORStarter/writeup-it.md) |
| 02 | XOR Properties  | Use XOR algebra to recover unknown keys from given XOR relations (byte‑wise XOR)              | [EN](CryptoHack/General/XOR/XORProperties/writeup-en.md) · [IT](CryptoHack/General/XOR/XORProperties/writeup-it.md) |
| 03 | Favourite byte  | Brute‑force all 256 possible single‑byte XOR keys and select the one producing readable ASCII plaintext           | [EN](CryptoHack/General/XOR/FavouriteByte/writeup-en.md) · [IT](CryptoHack/General/XOR/FavouriteByte/writeup-it.md) |
| 04 | You either know, XOR you don't  | Use a repeating-key XOR decryption with the recovered key over the whole ciphertext.           | [EN](CryptoHack/General/XOR/YouEitherKnowXORYouDon't/writeup-en.md) · [IT](CryptoHack/General/XOR/YouEitherKnowXORYouDon't/writeup-it.md) |
| 05 | Lemur XOR   | XOR two binary files byte‑by‑byte to recover hidden data            | [EN](CryptoHack/General/XOR/LemurXOR/writeup-en.md) · [IT](CryptoHack/General/XOR/LemurXOR/writeup-it.md) |
</details>
<details>
<summary><b>Mathematics</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Greatest Common Divisor  | Compute gcd(a, b) using Euclidean algorithm              | [EN](CryptoHack/General/Mathematics/GreatestCommonDivisor/writeup-en.md) · [IT](CryptoHack/General/Mathematics/GreatestCommonDivisor/writeup-it.md) |
| 02 | Extended GCD  | Compute gcd(a, b) using Euclidean algorithm              | [EN](CryptoHack/General/Mathematics/ExtendedGCD/writeup-en.md) · [IT](CryptoHack/General/Mathematics/ExtendedGCD/writeup-it.md) |
| 03 | Modular Arithmetic 1  | Reduce large numbers by a modulus to get small remainders              | [EN](CryptoHack/General/Mathematics/ModularArithmetic1/writeup-en.md) · [IT](CryptoHack/General/Mathematics/ModularArithmetic1/writeup-it.md) |
| 04 | Modular Arithmetic 2   | Use Fermat’s little theorem to simplify huge powers.  | [EN](CryptoHack/General/Mathematics/ModularArithmetic2/writeup-en.md) · [IT](CryptoHack/General/Mathematics/ModularArithmetic2/writeup-it.md) |
| 05 | Modular Inverting  | **Modular inverse** using extended Euclidean algorithm or Fermat's Little Theorem             | [EN](CryptoHack/General/Mathematics/ModularInverting/writeup-en.md) · [IT](CryptoHack/General/Mathematics/ModularInverting/writeup-it.md) |
</details>
<details>
<summary><b>Data formats</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Privacy Enhanced Email  | Parse a PEM file and extract the RSA private key              | [EN](CryptoHack/General/DataFormats/PrivacyEnhancedEmail/writeup-en.md) · [IT](CryptoHack/General/DataFormats/PrivacyEnhancedEmail/writeup-it.md) |
</details>
</details>
<details>
<summary><b>Symmetric Ciphers</b></summary>
<details>
<summary><b>How AES works</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Keyed Permutations  | Understand how AES implements a key‑dependent permutation over 128‑bit blocks and why such ciphers rely on one‑to‑one mappings to remain reversible              | [EN](CryptoHack/SymmetricCiphers/HowAesWorks/KeyedPermutations/writeup-en.md) · [IT](CryptoHack/SymmetricCiphers/HowAesWorks/KeyedPermutations/writeup-it.md) |
| 02 | Resisting Bruteforce | Understand how modern cryptanalysis evaluates single‑key attacks on AES and why even the best known improvements barely reduce the cost of exhaustive search              | [EN](CryptoHack/SymmetricCiphers/HowAesWorks/KeyedPermutations/writeup-en.md) · [IT](CryptoHack/SymmetricCiphers/HowAesWorks/KeyedPermutations/writeup-it.md) |
| 03 | Structure of AES | Understand how AES derives round keys from the original key and how AddRoundKey injects them into the state through XOR, making AES a keyed permutation.              | [EN](CryptoHack/SymmetricCiphers/HowAesWorks/StructureOfAES/writeup-en.md) · [IT](CryptoHack/SymmetricCiphers/HowAesWorks/StructureOfAES/writeup-it.md) |

</details>
<details>
<summary><b>Symmetric Starter</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Modes of Operation Starter  | Understand how block cipher modes transform a single‑block primitive like AES into a secure multi‑block encryption scheme and why incorrect mode selection can break confidentiality             | [EN](CryptoHack/SymmetricCiphers/SymmetricStarter/ModesOfOperationStarter/writeup-en.md) · [IT](CryptoHack/SymmetricCiphers/SymmetricStarter/ModesOfOperationStarter/writeup-it.md) |
| 02 | Passwords as Keys | Recognize why human‑chosen passwords make weak AES keys and how brute‑force attacks exploit low entropy to recover them despite the strength of the cipher           | [EN](CryptoHack/SymmetricCiphers/SymmetricStarter/PasswordAsKeys/writeup-en.md) · [IT](CryptoHack/SymmetricCiphers/SymmetricStarter/PasswordAsKeys/writeup-it.md) |
</details>
</details>

### OliCyber
<details>
<summary><b>Introduzione</b></summary>

<details>
<summary><b>Software</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Architetture  | Determine ELF architecture                | [EN](Olicyber/Introduzione/Software/01%20-%20Architetture/writeup-en.md) · [IT](Olicyber/Introduzione/Software/01%20-%20Architetture/writeup-it.md) |
| 02 | Librerie      | Find unusual shared libraries             | [EN](Olicyber/Introduzione/Software/02%20-%20Librerie/writeup-en.md) · [IT](Olicyber/Introduzione/Software/02%20-%20Librerie/writeup-it.md) |
| 03 | Sezioni       | Inspect ELF sections; hidden UTF-16LE data | [EN](Olicyber/Introduzione/Software/03%20-%20Sezioni/writeup-en.md) · [IT](Olicyber/Introduzione/Software/03%20-%20Sezioni/writeup-it.md) |
| 04 | Strings 1     | Extract literals with `strings`             | [EN](Olicyber/Introduzione/Software/04%20-%20Strings1/writeup-en.md) · [IT](Olicyber/Introduzione/Software/04%20-%20Strings1/writeup-it.md) |
| 05 | Strings 2     | Use Ghidra decompiler; reconstruct UTF-16LE | [EN](Olicyber/Introduzione/Software/05%20-%20Strings2/writeup-en.md) · [IT](Olicyber/Introduzione/Software/05%20-%20Strings2/writeup-it.md) |
| 06 | Strings 3     | XOR-protected flag; invert key to recover   | [EN](Olicyber/Introduzione/Software/06%20-%20Strings3/writeup-en.md) · [IT](Olicyber/Introduzione/Software/06%20-%20Strings3/writeup-it.md) |
| 07 | Stack 1       | Flag built on stack via per-byte `movb`     | [EN](Olicyber/Introduzione/Software/07%20-%20Stack1/writeup-en.md) · [IT](Olicyber/Introduzione/Software/07%20-%20Stack1/writeup-it.md) |
| 08 | Dynamic 1     | Dynamic tracing with `ltrace`                | [EN](Olicyber/Introduzione/Software/08%20-%20Dynamic1/writeup-en.md) · [IT](Olicyber/Introduzione/Software/08%20-%20Dynamic1/writeup-it.md) |
| 09 | Dynamic 2     | Syscall tracing with `strace`                 | [EN](Olicyber/Introduzione/Software/09%20-%20Dynamic2/writeup-en.md) · [IT](Olicyber/Introduzione/Software/09%20-%20Dynamic2/writeup-it.md) |
</details>
<details>
<summary><b>Crypto</b></summary>

| #  | Challenge                            | Technique                 | Writeup |
|----|--------------------------------------|---------------------------|---------|
| 01 | Encoding 1                         | ASCII decoding            | [EN](Olicyber/Introduzione/Crypto/01%20-%20Encoding1/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/01%20-%20Encoding1/writeup-it.md) |
| 02 | Encoding 2                         | Hex decode               | [EN](Olicyber/Introduzione/Crypto/02%20-%20Encoding2/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/02%20-%20Encoding2/writeup-it.md) |
| 03 | Encoding 3                         | Base64 + big-endian int  | [EN](Olicyber/Introduzione/Crypto/03%20-%20Encoding3/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/03%20-%20Encoding3/writeup-it.md) |
| 04 | XOR 1                              | XOR two hex messages     | [EN](Olicyber/Introduzione/Crypto/04%20-%20XOR1/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/04%20-%20XOR1/writeup-it.md) |
| 05 | XOR 2                              | Single-byte XOR brute force | [EN](Olicyber/Introduzione/Crypto/05%20-%20XOR2/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/05%20-%20XOR2/writeup-it.md) |
| 06 | One More Time Please                 | Many-Time Pad (XOR reuse) | [EN](Olicyber/Introduzione/Crypto/06%20-%20OneMoreTimePlease/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/06%20-%20OneMoreTimePlease/writeup-it.md) |
| 07 | PyCryptutorial 1                    | PyCryptodome examples (DES/AES/ChaCha20) | [EN](Olicyber/Introduzione/Crypto/07%20-%20PyCryptutotial1/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/07%20-%20PyCryptutotial1/writeup-it.md) |
| 08 | Congruenze Modulari                | Modular congruences       | [EN](Olicyber/Introduzione/Crypto/08%20-%20CongruenzeModulari/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/08%20-%20CongruenzeModulari/writeup-it.md) |
| 09 | Inverso Modulare                   | Modular inverse / extended Euclid | [EN](Olicyber/Introduzione/Crypto/09%20-%20InversoModulare/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/09%20-%20InversoModulare/writeup-it.md) |
| 10 | CRT                                | Chinese Remainder Theorem  | [EN](Olicyber/Introduzione/Crypto/10%20-%20CRT/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/10%20-%20CRT/writeup-it.md) |
| 11 | RSA Helpline                       | RSA basics                | [EN](Olicyber/Introduzione/Crypto/11%20-%20RSAHelpline/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/11%20-%20RSAHelpline/writeup-it.md) |
| 12 | DHelpline                          | Diffie–Hellman / DLP      | [EN](Olicyber/Introduzione/Crypto/12%20-%20DHelpline/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/12%20-%20DHelpline/writeup-it.md) |
| 13 | A Diffiecult Communication         | DH parameters + AES‑CBC   | [EN](Olicyber/Introduzione/Crypto/13%20-%20ADiffiecultCommunication/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/13%20-%20ADiffiecultCommunication/writeup-it.md) |
| 14 | PyCryptutorial 2                   | PyCryptodome: hash/HMAC/DSA/primality | [EN](Olicyber/Introduzione/Crypto/14%20-%20PyCryptutorial2/writeup-en.md) · [IT](Olicyber/Introduzione/Crypto/14%20-%20PyCryptutorial2/writeup.it.md) |

</details>
</details>

<details>
<summary><b>OIC</b></summary>

<details>
<summary><b>Web Security</b></summary>

| #  | Challenge        | Technique                  | Writeup |
|----|------------------|----------------------------|---------|
| 01 | NoRobotsHere     | `robots.txt` enumeration   | [EN](Olicyber/OIC/Web%20Security/01%20-%20NoRobotsHere/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/01%20-%20NoRobotsHere/writeup-it.md) |
| 02 | Headache         | HTTP response headers      | [EN](Olicyber/OIC/Web%20Security/02%20-%20Headache/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/02%20-%20Headache/writeup-it.md) |
| 03 | JustAReminder    | Client-side authentication | [EN](Olicyber/OIC/Web%20Security/03%20-%20JustAReminder/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/03%20-%20JustAReminder/writeup-it.md) |
| 04 | SitoVuoto        | Source code inspection     | [EN](Olicyber/OIC/Web%20Security/04%20-%20SitoVuoto/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/04%20-%20SitoVuoto/writeup-it.md) |
| 05 | ClickMe          | Client-side variable manipulation | [EN](Olicyber/OIC/Web%20Security/05%20-%20ClickMe/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/05%20-%20ClickMe/writeup-it.md) |
| 06 | CookieMonsterArmy | Session cookie forgery    | [EN](Olicyber/OIC/Web%20Security/06%20-%20CookieMonsterArmy/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/06%20-%20CookieMonsterArmy/writeup-it.md) |
| 07 | RickRoller       | HTTP redirect interception | [EN](Olicyber/OIC/Web%20Security/07%20-%20RickRoller/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/07%20-%20RickRoller/writeup-it.md) |
| 08 | ATooSmallReminder | Session ID enumeration    | [EN](Olicyber/OIC/Web%20Security/08%20-%20ATooSmallReminder/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/08%20-%20ATooSmallReminder/writeup-it.md) |
| 09 | iForgot          | Git repository exposure    | [EN](Olicyber/OIC/Web%20Security/09%20-%20iForgot/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/09%20-%20iForgot/writeup-it.md) |
| 10 | ConfuseMe        | PHP type juggling          | [EN](Olicyber/OIC/Web%20Security/10%20-%20ConfuseMe/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/10%20-%20ConfuseMe/writeup-it.md) |
| 11 | PasswordChanger3000 | IDOR / Token forgery    | [EN](Olicyber/OIC/Web%20Security/11%20-%20PasswordChanger3000/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/11%20-%20PasswordChanger3000/writeup-it.md) |
| 12 | BasicSQLi        | SQL injection              | [EN](Olicyber/OIC/Web%20Security/12%20-%20BasicSQLi/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/12%20-%20BasicSQLi/writeup-it.md) |
| 13 | IGotMagic!       | File upload RCE            | [EN](Olicyber/OIC/Web%20Security/13%20-%20IGotMagic!/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/13%20-%20IGotMagic!/writeup-it.md) |
| 14 | LightOrDark      | Local File Inclusion       | [EN](Olicyber/OIC/Web%20Security/14%20-%20LightOrDark/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/14%20-%20LightOrDark/writeup-it.md) |
| 15 | FlagsShop        | Client-side price tampering | [EN](Olicyber/OIC/Web%20Security/15%20-%20FlagsShop/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/15%20-%20FlagsShop/writeup-it.md) |
| 16 | TimeIsKey        | Timing attack              | [EN](Olicyber/OIC/Web%20Security/16%20-%20TimeIsKey/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/16%20-%20TimeIsKey/writeup-it.md) |
| 17 | ZioFrank         | Admin account takeover     | [EN](Olicyber/OIC/Web%20Security/17%20-%20ZioFrank/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/17%20-%20ZioFrank/writeup-it.md) |
| 18 | CStyleLogin      | PHP strcmp type juggling    | [EN](Olicyber/OIC/Web%20Security/18%20-%20CStyleLogin/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/18%20-%20CStyleLogin/writeup-it.md) |
| 19 | MakeAWish        | preg_match array bypass    | [EN](Olicyber/OIC/Web%20Security/19%20-%20MakeAWish/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/19%20-%20MakeAWish/writeup-it.md) |
| 20 | CuriousGeorge    | —                          | [EN](Olicyber/OIC/Web%20Security/20%20-%20CuriousGeorge/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/20%20-%20CuriousGeorge/writeup-it.md) |
| 21 | Sn4ckSh3nan1gans | SQL injection (Base64 JSON) | [EN](Olicyber/OIC/Web%20Security/21%20-%20Sn4ckSh3nan1gans/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/21%20-%20Sn4ckSh3nan1gans/writeup-it.md) |
| 22 | ShellsRevenge    | File upload RCE             | [EN](Olicyber/OIC/Web%20Security/22%20-%20ShellsRevenge/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/22%20-%20ShellsRevenge/writeup-it.md) |
| 23 | Admin's Secret   | SQL injection / Auth bypass | [EN](Olicyber/OIC/Web%20Security/23%20-%20Admin%27sSecret/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/23%20-%20Admin%27sSecret/writeup-it.md) |
| 24 | TrulyRandomSignature | Predictable RNG seed     | [EN](Olicyber/OIC/Web%20Security/24%20-%20TrulyRandomSignature/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/24%20-%20TrulyRandomSignature/writeup-it.md) |
| 25 | TIMP             | Command injection via cowsay | [EN](Olicyber/OIC/Web%20Security/25%20-%20TIMP/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/25%20-%20TIMP/writeup-it.md) |
| 26 | IfYouHaveNoTimeJustDon'tWait | SQL injection (blacklist bypass) | [EN](Olicyber/OIC/Web%20Security/26%20-%20IfYouHaveNoTimeJustDon%27tWait/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/26%20-%20IfYouHaveNoTimeJustDon%27tWait/writeup-it.md) |
| 27 | ShellsRevenge2   | File upload + LFI (RCE)     | [EN](Olicyber/OIC/Web%20Security/27%20-%20ShellsRevenge2/writeup-en.md) · [IT](Olicyber/OIC/Web%20Security/27%20-%20ShellsRevenge2/writeup-it.md) |

</details>

<details>
<summary><b>Network Security</b></summary>

| #  | Challenge                   | Technique                        | Writeup |
|----|-----------------------------|----------------------------------|---------|
| 01 | Useless                     | PCAP metadata / `capinfos`       | [EN](Olicyber/OIC/Network%20Security/01%20-%20Useless/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/01%20-%20Useless/writeup-it.md) |
| 02 | SniffnByte                  | Hex-encoded TCP payload          | [EN](Olicyber/OIC/Network%20Security/02%20-%20SniffnByte/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/02%20-%20SniffnByte/writeup-it.md) |
| 03 | ProtocolloDatagrammaUtente  | UDP stream reassembly            | [EN](Olicyber/OIC/Network%20Security/03%20-%20ProtocolloDatagrammaUtente/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/03%20-%20ProtocolloDatagrammaUtente/writeup-it.md) |
| 04 | G4tto                       | HTTP object export (JPEG)        | [EN](Olicyber/OIC/Network%20Security/04%20-%20G4tto/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/04%20-%20G4tto/writeup-it.md) |
| 05 | EasyStream                  | HTTP object export (HTML)        | [EN](Olicyber/OIC/Network%20Security/05%20-%20EasyStream/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/05%20-%20EasyStream/writeup-it.md) |
| 06 | PocaCola's Recipe           | HTTP multipart + AES ZIP         | [EN](Olicyber/OIC/Network%20Security/06%20-%20PocaCola%27sRecipe/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/06%20-%20PocaCola%27sRecipe/writeup-it.md) |
| 07 | Wordwang                    | Input pattern discovery, automation | [EN](Olicyber/OIC/Network%20Security/07%20-%20Wordwang/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/07%20-%20Wordwang/writeup-it.md) |
| 08 | SicurezzaDeiTrasporti       | TLS 1.3 decryption (SSLKEYLOG)   | [EN](Olicyber/OIC/Network%20Security/08%20-%20SicurezzaDeiTrasporti/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/08%20-%20SicurezzaDeiTrasporti/writeup-it.md) |
| 09 | That's A Lot Of F's         | Covert channel in MAC/EtherType | [EN](Olicyber/OIC/Network%20Security/09%20-%20That%27sALotOfF%27S/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/09%20-%20That%27sALotOfF%27S/writeup-it.md) |
| 10 | CHAOS                       | TCP chaos, timestamp sorting     | [EN](Olicyber/OIC/Network%20Security/10%20-%20CHAOS/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/10%20-%20CHAOS/writeup-it.md) |
| 11 | AMelodyInMyHead             | Weak nonce, replay attack | [EN](Olicyber/OIC/Network%20Security/11%20-%20AMelodyInMyHead/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/11%20-%20AMelodyInMyHead/writeup-it.md) |
| 12 | SuperSecretAgent0x42        | XOR challenge-response, key extraction | [EN](Olicyber/OIC/Network%20Security/12%20-%20SuperSecretAgent0x42/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/12%20-%20SuperSecretAgent0x42/writeup-it.md) |
| 13 | YouCompleteMe               | Side-channel (response size, ECB leaks) | [EN](Olicyber/OIC/Network%20Security/13%20-%20YouCompleteMe/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/13%20-%20YouCompleteMe/writeup-it.md) |
| 14 | DNSE-MailSecurity           | DNS SPF CNAME enumeration        | [EN](Olicyber/OIC/Network%20Security/14%20-%20DNSE-MailSecurity/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/14%20-%20DNSE-MailSecurity/writeup-it.md) |
| 15 | QuantumTransportLayer       | TLS SNI/ALPN, SAN analysis       | [EN](Olicyber/OIC/Network%20Security/15%20-%20QuantumTransportLayer/writeup-en.md) · [IT](Olicyber/OIC/Network%20Security/15%20-%20QuantumTransportLayer/writeup-it.md) |

</details>

<details>
<summary><b>Misc</b></summary>

| #  | Challenge    | Technique                     | Writeup |
|----|--------------|-------------------------------|---------|
| 01 | Bright Sun   | Visual steganography (highlights) | [EN](Olicyber/OIC/Misc/01%20-%20BrightSun/writeup-en.md) · [IT](Olicyber/OIC/Misc/01%20-%20BrightSun/writeup-it.md) |
| 03 | Dashed       | Multi-layer encoding (Morse → hex/binary → Base64 → ROT13) | [EN](Olicyber/OIC/Misc/03%20-%20Dashed/writeup-en.md) · [IT](Olicyber/OIC/Misc/03%20-%20Dashed/writeup-it.md) |

 </details>


<details>
<summary><b>Crypto</b></summary>

| #  | Challenge                            | Technique                 | Writeup |
|----|--------------------------------------|---------------------------|---------|
| 02 | TutteLeStradePortanoARoma            | Caesar cipher (ROT shift) | [EN](Olicyber/OIC/Crypto/02%20-%20TutteLeStradePortanoARoma/writeup-en.md) · [IT](Olicyber/OIC/Crypto/02%20-%20TutteLeStradePortanoARoma/writeup-it.md) |
| 03 | CryptingOnStructure                  | Baconian cipher (A/B)     | [EN](Olicyber/OIC/Crypto/03%20-%20CryptingOnStructure/writeup-en.md) · [IT](Olicyber/OIC/Crypto/03%20-%20CryptingOnStructure/writeup-it.md) |
| 04 | CorruptedKeyExchange                 | DH params injection (g=1) | [EN](Olicyber/OIC/Crypto/04%20-%20CorruptedKeyExchange/writeup-en.md) · [IT](Olicyber/OIC/Crypto/04%20-%20CorruptedKeyExchange/writeup-it.md) |
| 05 | 1337_XOR                            | Repeated-key XOR (known plaintext) | [EN](Olicyber/OIC/Crypto/05%20-%201337_XOR/writeup-en.md) · [IT](Olicyber/OIC/Crypto/05%20-%201337_XOR/writeup-it.md) |
| 06 | SecureKeyGenerator                  | Weak PRNG (timestamp) + AES-OFB | [EN](Olicyber/OIC/Crypto/06%20-%20SecureKeyGenerator/writeup-en.md) · [IT](Olicyber/OIC/Crypto/06%20-%20SecureKeyGenerator/writeup-it.md) |
| 07 | RSALaPrimaChiave                    | Textbook RSA (codebook)      | [EN](Olicyber/OIC/Crypto/07%20-%20RSALaPrimaChiave/writeup-en.md) · [IT](Olicyber/OIC/Crypto/07%20-%20RSALaPrimaChiave/writeup-it.md) |
| 08 | Classic Cipher                      | Rotor-like evolving key     | [EN](Olicyber/OIC/Crypto/08%20-%20ClassicCipher/writeup-en.md) · [IT](Olicyber/OIC/Crypto/08%20-%20ClassicCipher/writeup-it.md) |
| 11 | VeryStrongVigenere                  | Vigenère (known plaintext) | [EN](Olicyber/OIC/Crypto/11%20-%20VeryStrongVigenere/writeup-en.md) · [IT](Olicyber/OIC/Crypto/11%20-%20VeryStrongVigenere/writeup-it.md) |
| 18 | I like hashes                       | Per-character SHA-256 (rainbow) | [EN](Olicyber/OIC/Crypto/18%20-%20ILikeHashes/writeup-en.md) · [IT](Olicyber/OIC/Crypto/18%20-%20ILikeHashes/writeup-it.md) |

</details>

<details>
<summary><b>Software</b></summary>

| #  | Challenge     | Technique / Note                         | Writeup |
|----|---------------|-------------------------------------------|---------|
| 01 | Super Market  | integer overflow; ret2win via `flag()`    | [EN](Olicyber/OIC/Software/01%20-%20SuperMarket/writeup-en.md) · [IT](Olicyber/OIC/Software/01%20-%20SuperMarket/writeup-it.md) |
| 02 | Hidden Variable | hidden `int[]` flag in `.data`         | [EN](Olicyber/OIC/Software/02%20-%20HiddenVariable/writeup-en.md) · [IT](Olicyber/OIC/Software/02%20-%20HiddenVariable/writeup-it.md) |

</details>

</details>


</details>

</details>

### ITSCyberGame

<details>
<summary><b>ITASEC 2025</b></summary>

| Category   | Challenge         | Technique / Note         | Writeup |
|------------|-------------------|--------------------------|---------|
| Misc       | Decode            | Hidden QR in image       | [EN](ITSCyberGame/ITASEC_2025/Misc/Decode/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Misc/Decode/writeup-it.md) |
| Misc       | The Legend of the Hidden Code | Metadata (Exif)         | [EN](ITSCyberGame/ITASEC_2025/Misc/TheLegendOfTheHiddenCode/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Misc/TheLegendOfTheHiddenCode/writeup-it.md) |
| Misc       | Misty Morning     | Bit plane (Blue channel) | [EN](ITSCyberGame/ITASEC_2025/Misc/MistyMorning/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Misc/MistyMorning/writeup-it.md) |
| Crypto     | Mystery Code      | ROT13 substitution       | [EN](ITSCyberGame/ITASEC_2025/Crypto/MisteryCode/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Crypto/MisteryCode/writeup-it.md) |
| Misc       | Dreams Within Dreams | Strings in image file    | [EN](ITSCyberGame/ITASEC_2025/Misc/DreamsWithinDreams/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Misc/DreamsWithinDreams/writeup-it.md) |
| Crypto     | Grand Valse         | T9 predictive text cipher| [EN](ITSCyberGame/ITASEC_2025/Crypto/GrandValse/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Crypto/GrandValse/writeup-it.md) |
| Web        | There Is No Spoon    | Acrostic in HTML comment | [EN](ITSCyberGame/ITASEC_2025/Web/ThereIsNoSpoon/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Web/ThereIsNoSpoon/writeup-it.md) |
| Crypto     | The Signal           | Binary Morse, Base64, ROT47 | [EN](ITSCyberGame/ITASEC_2025/Crypto/TheSignal/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Crypto/TheSignal/writeup-it.md) |
| Misc       | The 1337 Vault      | Nested 7z extraction        | [EN](ITSCyberGame/ITASEC_2025/Misc/The1337Vault/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Misc/The1337Vault/writeup-it.md) |
| Misc       | Corrupted Memories  | Corrupted PNG header fix    | [EN](ITSCyberGame/ITASEC_2025/Misc/CorruptedMemories/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Misc/CorruptedMemories/writeup-it.md) |
| Crypto     | The Answer to the Ultimate Question of File | Single-byte XOR (key=42) | [EN](ITSCyberGame/ITASEC_2025/Crypto/TheAnswerToTheUltimateQuestionOfFile/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Crypto/TheAnswerToTheUltimateQuestionOfFile/writeup-it.md) |
| Web        | Stairway to Flag    | Client-side source inspection | [EN](ITSCyberGame/ITASEC_2025/Web/StairwayToFlag/writeup-en.md) · [IT](ITSCyberGame/ITASEC_2025/Web/StairwayToFlag/writeup-it.md) |

</details>


<details>
<summary><b>Girone 2026</b></summary>

<details>
<summary><b>1a_Giornata</b></summary>

| Category | Challenge | Technique / Note | Writeup |
|----------|-----------|------------------|---------|
| Misc    | Fischietto | PNG stego + WAV (Morse) | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Misc/Fischietto/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Misc/Fischietto/writeup-it.md) |
| OSINT   | SubWaySurfer | Google-indexed comments; Base64 then ROT13 | [EN](ITSCyberGame/Girone_2026/1a_Giornata/OSINT/SubWaySurfer/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/OSINT/SubWaySurfer/writeup-it.md) |
| Web     | BZZZZZ! | API chaining; session cookies & header manipulation | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Web/BZZZZZ!/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Web/BZZZZZ!/writeup-it.md) |
| SSH     | Bosh | Bash alias misdirection; bypass with absolute paths; hidden dotfiles | [EN](ITSCyberGame/Girone_2026/1a_Giornata/SSH/Bosh/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/SSH/Bosh/writeup-it.md) |
| SSH     | FollowTheRainbow | `PROMPT_COMMAND` inspection; investigate non-standard binaries (`/usr/local/bin/color-changer`) | [EN](ITSCyberGame/Girone_2026/1a_Giornata/SSH/FollowTheRainbow/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/SSH/FollowTheRainbow/writeup-it.md) |
| OSINT   | Deep Dive | SQLite forensics; hex + Base64 decoding | [EN](ITSCyberGame/Girone_2026/1a_Giornata/OSINT/DeepDive/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/OSINT/DeepDive/writeup-it.md) |
| Web     | IlPiccoloNegozioOnline | Base64 cookie tampering / client-side cookie manipulation | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Web/IlPiccoloNegozioOnline/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Web/IlPiccoloNegozioOnline/writeup-it.md) |
| Misc    | Ma che bello era il 2013... | Zip password cracking (rockyou); hex decode | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Misc/MaCheBelloEraIl2013/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Misc/MaCheBelloEraIl2013/writeup-it.md) |
| Software| OrbitalDecay | UTF-16LE in .rodata | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Software/OrbitalDecay/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Software/OrbitalDecay/writeup-it.md) |
| Software| WhoAreYou | Buffer overflow + null byte injection | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Software/WhoAreYou/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Software/WhoAreYou/writeup-it.md) |
| Network | NetworkSpy | Writeup coming soon | [EN](ITSCyberGame/Girone_2026/1a_Giornata/Network/NetworkSpy/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/1a_Giornata/Network/NetworkSpy/writeup-it.md) |

</details>

<details>
<summary><b>2a_Giornata</b></summary>

| Category | Challenge | Technique / Note | Writeup |
|----------|-----------|------------------|---------|
| Crypto   | TheGroceryLeak | Repeated-key XOR; key hidden in ODS prices | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Crypto/TheGroceryLeak/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Crypto/TheGroceryLeak/writeup-it.md) |
| Misc     | Six76Seven | Audio stego / LSB or appended data | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Misc/Six76Seven/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Misc/Six76Seven/writeup-it.md) |
| Misc     | IlBackupSbagliato | Encrypted backup / hardcoded creds | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Misc/IlBackupSbagliato/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Misc/IlBackupSbagliato/writeup-it.md) |
| Pwn      | CorruptedCode | Noisy text parsing; regex + automation | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Pwn/CorruptedCode/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Pwn/CorruptedCode/writeup-it.md) |
| SSH      | GhostInTheLogs | Logs exposure; base64 in syslog | [EN](ITSCyberGame/Girone_2026/2a_Giornata/SSH/GhostInTheLogs/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/SSH/GhostInTheLogs/writeup-it.md) |
| SSH      | HawkinsLab | Upside-down SSH key; unicode fix | [EN](ITSCyberGame/Girone_2026/2a_Giornata/SSH/HawkinsLab/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/SSH/HawkinsLab/writeup-it.md) |
| Web      | PlayStation.Store | Client-side promo + cookie tampering | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Web/PlaystationStore/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Web/PlaystationStore/writeup-it.md) |
| Software | TheSecretShop | PCAP for creds; hidden dev endpoint | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Software/TheSecretShop/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Software/TheSecretShop/writeup-it.md) |
| Software | WhoAreYou2 | Ret2win with null byte trick | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Software/WhoAreYou2/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Software/WhoAreYou2/writeup-it.md) |
| Software | FerrisWheel | Cyclic additive cipher (Rust) | [EN](ITSCyberGame/Girone_2026/2a_Giornata/Software/FerrisWheel/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/2a_Giornata/Software/FerrisWheel/writeup-it.md) |

</details>

<details>
<summary><b>3a_Giornata</b></summary>

| Category | Challenge | Technique / Note | Writeup |
|----------|-----------|------------------|---------|
| Web      | Your money are safe (Bank) | SQL injection + IDOR | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Web/YourMoneyAreSafe(Bank)/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Web/YourMoneyAreSafe(Bank)/writeup-it.md) |
| Web      | Enterprise Access Gateway v2.1 | `alg=none` token forgery | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Web/EnterpriseAccessGatewayv2.1/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Web/EnterpriseAccessGatewayv2.1/writeup-it.md) |
| Crypto   | Fish | Many-Time Pad (XOR reuse) + weak password | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Crypto/Fish/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Crypto/Fish/writeup-it.md) |
| Network  | But it was cheap! | PCAP analysis; ONVIF / Base64 exfiltration | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Network/ButItWasCheap/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Network/ButItWasCheap/writeup-it.md) |
| Software | BackupUnlocker | Static binary analysis; runtime string encoder + Vigenère-like transform | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Software/BackupUnlocker/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Software/BackupUnlocker/writeup-it.md) |
| Software | EmojiCipher | — | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Software/EmojiCipher/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Software/EmojiCipher/writeup-it.md) |
| Misc    | Emergency Access | Restricted shell; hidden DEBUG command and trivial arithmetic unlock | [EN](ITSCyberGame/Girone_2026/3a_Giornata/Misc/EmergencyAccess/writeup-en.md) · [IT](ITSCyberGame/Girone_2026/3a_Giornata/Misc/EmergencyAccess/writeup-it.md) |

</details>
</details>

</details>

<details>
<summary><b>In presenza 2026 PADOVA</b></summary>

<details>
<summary><b>Quarti di Finale</b></summary>

| Category | Challenge | Technique / Note | Writeup |
|----------|-----------|------------------|---------|
| OSINT    | Girolamo Trombetta | Satellite imagery geolocation → local extinction | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/OSINT/GirolamoTrombetta/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/OSINT/GirolamoTrombetta/writeup-it.md) |
| Misc     | The Insider Threat | Forensic DB analysis (SQLite) | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Misc/TheInsiderThreat/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Misc/TheInsiderThreat/writeup-it.md) |
| Web      | Workflow Runner    | Insecure Python pickle deserialization → RCE | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Web/WorkflowRunner/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Web/WorkflowRunner/writeup-it.md) |
| Software | Labyrinth Protocol | Custom verification reverse → chunk enumeration | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Software/LabyrinthProtocol/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Software/LabyrinthProtocol/writeup-it.md) |
| Network  | We Are Under Attack! | PCAP analysis; blind boolean-based SQLi extraction | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Network/WeAreUnderAttack/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Network/WeAreUnderAttack/writeup-it.md) |
| SSH      | Internal Service   | SSH key crack → internal HTTP access | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/SSH/InternalService/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/SSH/InternalService/writeup-it.md) |
| Crypto   | Shuffled Snapshot  | Textbook RSA per-block (no padding) + block shuffle | [EN](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Crypto/ShuffledSnapshot/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/QuartiDiFinale/Crypto/ShuffledSnapshot/writeup-it.md) |

</details>

<details>
<summary><b>Semifinale</b></summary>

| Category | Challenge | Technique / Note | Writeup |
|----------|-----------|------------------|---------|
| Web      | HOLD IT!  | Score oracle → greedy brute, stored XSS to steal admin cookie, path traversal via encoded slashes | [EN](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Web/HoldIt/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Web/HoldIt/writeup-it.md) |
| Crypto   | Is that a...? | False extension (magic bytes), PNG chunk metadata, AES-ZIP appended after IEND, LSB stego | [EN](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Crypto/IsThatA/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Crypto/IsThatA/writeup-it.md) |
| Misc     | Broken    | Hidden `.git/` + HEAD renamed; QR degraded by single-pixel flips | [EN](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Broken/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Broken/writeup-it.md) |
| Misc     | The Data Exfiltration | Accidental API key commit → mass exfiltration; correlate git/logs/S3/billing | [EN](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/TheDataExfiltration/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/TheDataExfiltration/writeup-it.md) |
| Misc     | Matrix    | Obfuscated client-side JS; hardcoded arrays reveal flag | [EN](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Matrix/writeup-en.md) · [IT](ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Matrix/writeup-it.md) |

</details>

<details>
<summary><b>Finale</b></summary>

| Category | Challenge | Technique / Note | Writeup |
|----------|-----------|------------------|---------|

</details>

</details>

### FCSC

<details>
<summary><b>FCSC 2022 — Misc</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | A l'envers  | Automation / string reversal    | [EN](FCSC/2022/Misc/AL'Envers/writeup-en.md) · [IT](FCSC/2022/Misc/AL'Envers/writeup-it.md) |
| 02  | QRCode      | QR repair — restore finder pattern centers | [EN](FCSC/2022/Misc/QRCode/writeup-en.md) · [IT](FCSC/2022/Misc/QRCode/writeup-it.md) |
| 03  | Wi‑Fi       | WPA2 decryption / Wireshark (pcapng) | [EN](FCSC/2022/Misc/Wi-Fi/writeup-en.md) · [IT](FCSC/2022/Misc/Wi-Fi/writeup-it.md) |

</details>


<details>
<summary><b>FCSC 2022 — Web</b></summary>

| #  | Challenge | Technique / Note | Writeup |
|----|-----------|------------------|--------|
| 01 | Header    | HTTP header auth via custom header | [EN](FCSC/2022/Web/Header/writeup-en.md) · [IT](FCSC/2022/Web/Header/writeup-it.md) |

</details>


<details>
<summary><b>FCSC 2022 — Crypto</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | A l'aise    | Vigenère (known key)            | [EN](FCSC/2022/Crypto/Al'Aise/writeup-en.md) · [IT](FCSC/2022/Crypto/Al'Aise/writeup-it.md) |

</details>

### 404CTF
<details>
<summary><b>2025</b></summary>
</details>
<details>
<summary><b>2026</b></summary>
<details>
<summary><b>OSINT</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Chaud Devant | GeoInt · Reverse Image Search · Subject Identification  | [EN](404CTF/2026/OSINT/ChaudDevant/writeup-en.md) · [IT](404CTF/2026/OSINT/ChaudDevant/writeup-it.md) |
| 02  | Monsieur C : Découverte | Social Media | [EN](404CTF/2026/OSINT/MonsieurCDecouverte/writeup-en.md) · [IT](404CTF/2026/OSINT/MonsieurCDecouverte/writeup-it.md) |
| 03  | Doctor Es Langues | EXIF · Wayback Machine | [EN](404CTF/2026/OSINT/DoctorEsLangues/writeup-en.md) · [IT](404CTF/2026/OSINT/DoctorEsLangues/writeup-it.md) |
| 04  | Canular savant (1/3) | GeoInt · Web Research | [EN](404CTF/2026/OSINT/CanularSavant1/writeup-en.md) · [IT](404CTF/2026/OSINT/CanularSavant1/writeup-it.md) |
| 05  | C'était caché | Git Forensics · Web Research | [EN](404CTF/2026/OSINT/C'EtaitCache/writeup-en.md) · [IT](404CTF/2026/OSINT/C'EtaitCache/writeup-it.md) |
| 06  | Metro OSINT Dodo | Web Research | [EN](404CTF/2026/OSINT/MetroOSINTDodo/writeup-en.md) · [IT](404CTF/2026/OSINT/MetroOSINTDodo/writeup-it.md) |
| 07  | Canular savant (2/3) | Web Research · Lyrics Analysis | [EN](404CTF/2026/OSINT/CanularSavant2/writeup-en.md) · [IT](404CTF/2026/OSINT/CanularSavant2/writeup-it.md) |
| 08  | Papioutai | Web Research · Archive Research | [EN](404CTF/2026/OSINT/Papioutai/writeup-en.md) · [IT](404CTF/2026/OSINT/Papioutai/writeup-it.md) |
| 16  | Canular savant (3/3) | GeoInt · Solar Alignment · Web Research | [EN](404CTF/2026/OSINT/CanularSavant3/writeup-en.md) · [IT](404CTF/2026/OSINT/CanularSavant3/writeup-it.md) |

</details>

<details>
<summary><b>Forensic</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Exfiltration Kantik (1/3) | Network Analysis · CVE Research | [EN](404CTF/2026/Forensics/ExfiltrationKantik1/writeup-en.md) · [IT](404CTF/2026/Forensics/ExfiltrationKantik1/writeup-it.md) |
| 02  | Extraction d'ADNs | DNS Tunneling · Base32 | [EN](404CTF/2026/Forensics/ExtractionD'ADNs/writeup-en.md) · [IT](404CTF/2026/Forensics/ExtractionD'ADNs/writeup-it.md) |
| 03  | Curieux SMS | SQLite Database Analysis · Android | [EN](404CTF/2026/Forensics/CurieuxSMS/writeup-en.md) · [IT](404CTF/2026/Forensics/CurieuxSMS/writeup-it.md) |
</details>

<details>
<summary><b>Quantum Computing</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Le nouveau de Broglie !? | Qiskit Circuit Manipulation | [EN](404CTF/2026/Quantique/LeNouveauDeBroglie/writeup-en.md) · [IT](404CTF/2026/Quantique/LeNouveauDeBroglie/writeup-it.md) |

</details>
</details>

### StarHackademinINT

<details>
<summary><b>2026</b></summary>

<details>
<summary><b>Essential</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Vous N'avez Pas Les Bases | Linux basics / environment understanding | [EN](StarHackademinINT/2026/Essential/VousNavezPasLesBasesProject/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/VousNavezPasLesBasesProject/writeup-it.md) |
| 02  | Baby Shark | CLI / file manipulation basics | [EN](StarHackademinINT/2026/Essential/BabyShark/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/BabyShark/writeup-it.md) |
| 03  | Linux Hackademy : SSH | SSH access / system basics | [EN](StarHackademinINT/2026/Essential/LinuxHackademySSH/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/LinuxHackademySSH/writeup-it.md) |
| 04  | Apprivoiser le Renard | Linux / shell / path trick | [EN](StarHackademinINT/2026/Essential/ApprivoiserLeRenard/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/ApprivoiserLeRenard/writeup-it.md) |
| 05  | Linux Hackademy : Fichier Caché | Hidden files / Linux basics | [EN](StarHackademinINT/2026/Essential/LinuxHackademyFichierCache/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/LinuxHackademyFichierCache/writeup-it.md) |
| 06  | Linux Hackademy : Manual | `man` pages / command discovery | [EN](StarHackademinINT/2026/Essential/LinuxHackademyManual/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/LinuxHackademyManual/writeup-it.md) |
| 07  | Linux Hackademy : Find | `find` command / file search | [EN](StarHackademinINT/2026/Essential/LinuxHackademyFind/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/LinuxHackademyFind/writeup-it.md) |
| 08  | Linux Hackademy : Sudo | Privilege escalation / sudo | [EN](StarHackademinINT/2026/Essential/LinuxHackademySudo/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/LinuxHackademySudo/writeup-it.md) |
| 09  | Net Le Cat | Network / file transfer basics | [EN](StarHackademinINT/2026/Essential/NetLeCat/writeup-en.md) · [IT](StarHackademinINT/2026/Essential/NetLeCat/writeup-it.md) |

</details>

<details>
<summary><b>Misc</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Stegartifice 1/3 | Steganography / image analysis | [EN](StarHackademinINT/2026/Misc/Stegartifice1/writeup-en.md) · [IT](StarHackademinINT/2026/Misc/Stegartifice1/writeup-it.md) |
| 02  | Fichier Cassé | Corrupted DOCX / ZIP archive inspection | [EN](StarHackademinINT/2026/Misc/FichierCasse/writeup-en.md) · [IT](StarHackademinINT/2026/Misc/FichierCasse/writeup-it.md) |
| 03  | Let me out | Escape / puzzle / constrained environment | [EN](StarHackademinINT/2026/Misc/LetMeOut/writeup-en.md) · [IT](StarHackademinINT/2026/Misc/LetMeOut/writeup-it.md) |
| 04  | Zumba;Cafew | Misc / obfuscation / decoding | [EN](StarHackademinINT/2026/Misc/ZumbaCafew/writeup-en.md) · [IT](StarHackademinINT/2026/Misc/ZumbaCafew/writeup-it.md) |
| 05  | Mais elle fuit(e) les caméras | Forensics / CCTV / visual analysis | [EN](StarHackademinINT/2026/Misc/MaisElleFuiteLesCameras/writeup-en.md) · [IT](StarHackademinINT/2026/Misc/MaisElleFuiteLesCameras/writeup-it.md) |
| 06  | Stegartifice 2/3 | Steganography / image analysis | [EN](StarHackademinINT/2026/Misc/Stegartifice2/writeup-en.md) · [IT](StarHackademinINT/2026/Misc/Stegartifice2/writeup-it.md) |

</details>

<details>
<summary><b>Crypto</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Une invitation mystère | Crypto / hidden message / metadata | [EN](StarHackademinINT/2026/Crypto/UneInvitationMystere/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/UneInvitationMystere/writeup-it.md) |
| 02  | Déguisement Raffiné | Crypto / pattern recognition and decoding | [EN](StarHackademinINT/2026/Crypto/DeguisementRaffine/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/DeguisementRaffine/writeup-it.md) |
| 03  | Lettre interceptée | Ciphertext analysis / classic crypto | [EN](StarHackademinINT/2026/Crypto/LettreInterceptée/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/LettreInterceptée/writeup-it.md) |
| 04  | RSQuoi | RSA / modular arithmetic | [EN](StarHackademinINT/2026/Crypto/RSQuoi/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/RSQuoi/writeup-it.md) |
| 05  | Un modulo bien déguisé | Modular arithmetic / crypto disguise | [EN](StarHackademinINT/2026/Crypto/UnModuloBienDéguisé/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/UnModuloBienDéguisé/writeup-it.md) |
| 06  | Fêter, CBC sa garde | CBC / block mode exploitation | [EN](StarHackademinINT/2026/Crypto/FeterCBCSaGarde/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/FeterCBCSaGarde/writeup-it.md) |
| 06  | SéCuivrisé | Crypto / custom encoding / transformation | [EN](StarHackademinINT/2026/Crypto/SeCuivrise/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/SeCuivrise/writeup-it.md) |
| 07  | Too Big and Too Small | RSA / multi-prime / partial key recovery | [EN](StarHackademinINT/2026/Crypto/TooBigAndTooSmall/writeup-en.md) · [IT](StarHackademinINT/2026/Crypto/TooBigAndTooSmall/writeup-it.md) |

</details>

<details>
<summary><b>Binary</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Le Jeu du Marteau 1 | Binary exploitation / local challenge | [EN]() · [IT]() |
| 02  | Le Jeu du Marteau 2 | Binary exploitation / local challenge | [EN]() · [IT]() |

</details>

<details>
<summary><b>OSINT</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Who's that Pokémon | OSINT / image recognition | [EN](StarHackademinINT/2026/Osint/WhosThatPokemon/writeup-en.md) · [IT](StarHackademinINT/2026/Osint/WhosThatPokemon/writeup-it.md) |
| 02  | La fête est pas finie | OSINT / contextual clues | [EN](StarHackademinINT/2026/Osint/LaFeteEstPasFinie/writeup-en.md) · [IT](StarHackademinINT/2026/Osint/LaFeteEstPasFinie/writeup-it.md) |
| 03  | Un invité mystère | OSINT / investigation | [EN](StarHackademinINT/2026/Osint/UnInviteMystere/writeup-en.md) · [IT](StarHackademinINT/2026/Osint/UnInviteMystere/writeup-it.md) |
| 04  | Where's that Pokémon ? | OSINT / image recognition | [EN](StarHackademinINT/2026/Osint/WheresThatPokémon/writeup-en.md) · [IT](StarHackademinINT/2026/Osint/WheresThatPokémon/writeup-it.md) |
| 05  | Histogit | OSINT / GitHub commit history | [EN](StarHackademinINT/2026/Osint/Histogit/writeup-en.md) · [IT](StarHackademinINT/2026/Osint/Histogit/writeup-it.md) |
| 06  | Hackadeski | OSINT / web research | [EN]() · [IT]() |

</details>

<details>
<summary><b>Reverse</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Dans la foule | Reverse engineering / filtering / recognizer | [EN](StarHackademinINT/2026/Reverse/DansLaFoule/writeup-en.md) · [IT](StarHackademinINT/2026/Reverse/DansLaFoule/writeup-it.md) |
| 02  | Crackme Easy | Reverse engineering / beginner crackme | [EN](StarHackademinINT/2026/Reverse/CrackmeEasy/writeup-en.md) · [IT](StarHackademinINT/2026/Reverse/CrackmeEasy/writeup-it.md) |
| 03  | Based Crackme | Reverse engineering / crackme | [EN](StarHackademinINT/2026/Reverse/BasedCrackme/writeup-en.md) · [IT](StarHackademinINT/2026/Reverse/BasedCrackme/writeup-it.md) |
| 04  | Crackme Medium | Reverse engineering / medium crackme | [EN](StarHackademinINT/2026/Reverse/CrackmeMedium/writeup-en.md) · [IT](StarHackademinINT/2026/Reverse/CrackmeMedium/writeup-it.md) |

</details>

<details>
<summary><b>Web</b></summary>

| #  | Challenge   | Technique / Note                | Writeup |
|-----|-------------|---------------------------------|--------|
| 01  | Web 101 | Web basics / small app exploitation | [EN](StarHackademinINT/2026/Web/Web101/writeup-en.md) · [IT](StarHackademinINT/2026/Web/Web101/writeup-it.md) |
| 02  | Flappy Ozgur | Web / client-side challenge | [EN](StarHackademinINT/2026/Web/FlappyOzgur/writeup-en.md) · [IT](StarHackademinINT/2026/Web/FlappyOzgur/writeup-it.md) |
| 03  | Boutique Suspecte 1/2 | Web / app review / auth bypass | [EN](StarHackademinINT/2026/Web/BoutiqueSuspecte1/writeup-en.md) · [IT](StarHackademinINT/2026/Web/BoutiqueSuspecte1/writeup-it.md) |
| 04  | Pas Croisable | DOM XSS / cookie theft via admin message | [EN](StarHackademinINT/2026/Web/PasCroisable/writeup-en.md) · [IT](StarHackademinINT/2026/Web/PasCroisable/writeup-it.md) |

</details>

</details>

---
## Repository Structure

```
<Competition>/
└── <Edition or Year>/
    └── <Category>/
        └── <Challenge>/
            ├── writeup-en.md
            └── writeup-it.md
```

Each challenge folder contains writeups in **English** and **Italian**.

---

## License

This repository is for educational purposes only. All challenges belong to their respective organizers.
