# Part E – Attack on the proposed RSA‑based key transport

**Claim to refute** – The developer argues that the scheme is secure because
* a random 1024‑bit value `R` is encrypted with textbook RSA,
* the public exponent is `e = 2^{16}+1` (so “not small”),
* the result is truncated to the least‑significant 1024 bits and finally
* a collision‑resistant hash (SHA‑256) is applied.

We show a *practical chosen‑ciphertext attack* that recovers the session key
`K = SHA‑256(R)` for **any** execution of the protocol.
The attack follows directly from the homomorphic property of textbook RSA and
the server’s deterministic truncation.

---

## 1.  Observations about the server’s computation

* RSA encryption is multiplicative:
  \[ (a\cdot b)^{e} \equiv a^{e}\,b^{e} \pmod N. \]
* The server decrypts a ciphertext `C` by computing
  \[ R' = C^{d} \bmod N. \]
* Afterwards it **truncates** `R'` to the least‑significant 1024 bits:
  \[ \tilde R = R' \bmod 2^{1024}. \]
  Because the modulus `N` is 3072 bits, `N > 2^{1024}` and therefore the
  truncation is simply a reduction modulo `2^{1024}`.
* The final session key is
  \[ K = \text{SHA‑256}(\tilde R). \]

## 2.  Exploiting the multiplicative property

Let `C^{*}` be the legitimate ciphertext of a target session, i.e. 
`C^{*}=R^{e} \bmod N` with the (unknown) random value `R`.
For any integer `t ≥ 0` the attacker can construct the *modified ciphertext*

\[ C_{t} \;=\; 2^{e t}\, C^{*} \bmod N. \tag{1}\]

Because RSA is homomorphic, the server’s decryption yields

\[ R'_{t} \;=\; (2^{t} R)^{e d} \bmod N \;=\; 2^{t} R \bmod N. \]
The subsequent truncation gives
\[ \tilde R_{t} \;=\; R'_{t} \bmod 2^{1024} \;=\; (2^{t} R) \bmod 2^{1024}. \tag{2}\]
Thus the server will finally use the key
\[ K_{t}=\text{SHA‑256}\bigl((2^{t}R)\bmod 2^{1024}\bigr). \]
The attacker controls `t` and receives from the server an **authenticated‑
encryption** of a *publicly known* fixed message `M` encrypted under `K_{t}`.
Because the AE scheme (e.g. AES‑GCM) is public, the attacker can test a guessed
key by trying to decrypt the ciphertext and checking the MAC.
Hence the attacker possesses an **oracle**:
for any `t` it can obtain a ciphertext that *accepts* exactly the key `K_{t}`.

## 3.  Recovering the full 1024‑bit value `R`

Equation (2) shows that `\tilde R_{t}` is just the left‑shift of `R` by `t`
bits, reduced modulo `2^{1024}`.  Consequently:
* for `t = 1023` the low 1024 bits consist solely of the **least‑significant
  bit** `b_{0}` of `R` placed at the most‑significant position:
  \[ \tilde R_{1023}= b_{0}\,2^{1023}. \]
* for `t = 1022` the low bits contain the two least‑significant bits
  `b_{0}b_{1}` shifted left by 1022, and so on.

The attacker proceeds iteratively:
1. **Query `t = 1023`.**  There are only two possible values for `\tilde R_{1023}`
   (corresponding to `b_{0}=0` or `1`).  The attacker tries the two candidate
   keys
   \[ K^{(0)} = \text{SHA‑256}(0),\qquad K^{(1)} = \text{SHA‑256}(2^{1023}) \]
   to decrypt the received ciphertext.  Exactly one will succeed – that gives
   `b_{0}`.
2. **Query `t = 1022`.**  Now the attacker knows `b_{0}` and must decide the
   next bit `b_{1}`.  The four possibilities for the least‑significant two bits
   are `00,01,10,11`.  For each candidate `x\in\{0,1,2,3\}` the attacker forms
   \[ \tilde R_{1022}(x)= x\,2^{1022} \] and tests the corresponding key
   `SHA‑256(\tilde R_{1022}(x))`.  The correct key is identified, revealing
   `b_{1}`.
3. **Continue decreasing `t`.**  At step `k` (`t = 1024‑k`) the attacker has
   already recovered the `k‑1` least‑significant bits of `R`.  There are only
   two possibilities for the next bit, so a single trial‑and‑error test
   identifies it.

The process requires exactly **1024 queries** to the server and at most **2
hash / decrypt attempts per query**.  All operations are *polynomial* (the
hash and AE decryption are negligible).  The total work is on the order of a
few thousand inexpensive cryptographic operations, which is trivially
practical on any modern machine.

Once all bits `b_{0},…,b_{1023}` are known, the attacker has reconstructed the
original random value `R`.  The session key is then obtained directly as
\[ K = \text{SHA‑256}(R). \]

## 4.  Why the developer’s arguments do not help
* **“Avoid small `e`.”**  The exponent `65537` is indeed not “tiny”, but the
  attack does **not** rely on small‑exponent weaknesses; it uses the **multiplicative** nature of *any* RSA exponent.
* **“Hash the random value.”**  Hashing only hides `R` if the attacker cannot
  obtain *any* information about the pre‑hash value.  The chosen‑ciphertext
  queries give the attacker exactly the *bits* of `R` (via the shift‑truncation
  relationship), so the hash becomes irrelevant.
* **“Large modulus.”**  The large 3072‑bit modulus simply ensures that the
  truncation to 1024 bits is well‑defined; it does **not** prevent the above
  recovery because the attacker never needs to invert the RSA operation –
  the server does the decryption for him.

## 5.  Efficiency and practicality
| Step | Operations | Cost (≈) |
|------|------------|----------|
| Create `C_t` | one modular multiplication (`2^{e t}`·`C*` mod `N`) | negligible (fast exponentiation) |
| Server decryption & truncation | one RSA decryption, one modulo `2^{1024}` | performed by the server (attacker just sends data) |
| Key test | compute SHA‑256 of a 1024‑bit candidate, perform one AE decryption & MAC check | < 1 µs on a laptop |
| Number of rounds | 1024 queries, ≤2 tests per query | ~2 k SHA‑256 / AE ops total |

Overall runtime is well under a second on a modest workstation; network latency
dominates, but even with typical Internet round‑trip times the whole attack
finishes in a matter of minutes.

---

## 6.  Conclusion
The protocol is **insecure**.  By exploiting RSA’s multiplicative property and
the server’s deterministic truncation, an adversary can recover every bit of the
random value `R` with only 1024 adaptive chosen‑ciphertext queries and a few
thousand cheap hash/decryption operations.  Consequently the session key
`K = SHA‑256(R)` is recovered, breaking confidentiality for the entire session.
The developer’s informal arguments about “large exponent”, “large modulus” and
“collision‑resistant hash” do not address this fundamental chosen‑ciphertext
vulnerability.
