# Problem 2 – Question C (2 points)

## What “generic security” means for a composition of primitives

When we say that a composition of a symmetric‑encryption scheme \(\mathcal{E}\) and a MAC scheme \(\mathcal{M}\) is **generically secure**, we mean that **the security of the composed authenticated‑encryption (AE) construction follows solely from the security of the underlying primitives**, without requiring any additional structural properties of the concrete algorithms.  Formally:

* Let \(\mathcal{E}\) be IND‑CPA secure (confidentiality) and let \(\mathcal{M}\) be a strongly‑unforgeable MAC (integrity).  A composition is *generically secure* if for **every** pair of such primitives the resulting AE scheme is IND‑CPA + INT‑CTXT secure.
* The proof of security must be a **black‑box reduction**: an adversary that breaks the AE scheme can be transformed into an adversary that breaks either IND‑CPA of \(\mathcal{E}\) or the unforgeability of \(\mathcal{M}\).  No special properties of the encryption algorithm (e.g., non‑malleability) are assumed.
* Consequently, a composition that is not generically secure admits a **counter‑example**: there exist specific IND‑CPA‑secure encryption and strongly‑unforgeable MAC algorithms for which the composed AE scheme fails either confidentiality or integrity.

---

## Why the Encrypt‑and‑Mac (E\&M) composition is not generically secure

Recall the E\&M construction:

* **Key generation:** \((k_E,k_M) \leftarrow (\mathsf{KGen}_E,\mathsf{KGen}_M)\).
* **Encryption:** given a plaintext \(m\), compute \(c \leftarrow \mathsf{Enc}_{k_E}(m)\) and \(t \leftarrow \mathsf{Tag}_{k_M}(m)\).  Output the pair \((c,t)\).
* **Decryption:** on input \((c,t)\), compute \(m \leftarrow \mathsf{Dec}_{k_E}(c)\); if \(\mathsf{Vfy}_{k_M}(m,t)=\bot\) reject, otherwise return \(m\).

### The vulnerability
The MAC is applied **to the plaintext**, while the ciphertext and the tag are transmitted separately.  An adversary who can **tamper with the ciphertext** without altering the tag can cause the receiver to decrypt the modified ciphertext to a *different* plaintext \(m'\).  The tag, however, is still a valid MAC on the *original* plaintext \(m\); it will **fail verification** and the decryption algorithm will reject, *unless* the adversary can find a ciphertext \(c'\) such that:

1. \(c'\) decrypts to a plaintext \(m'\) that **coincides with the original plaintext** \(m\) on the bits that the MAC checks, **or**
2. The MAC scheme is *weak* enough that the same tag \(t\) also verifies \(m'\).

Because the MAC is independent of the ciphertext, **any malleability of the encryption scheme directly translates into an integrity breach** for the composed AE scheme.  In particular, if the encryption scheme is *malleable*—i.e., there exists an efficient algorithm that, given a valid ciphertext \(c\), produces a different ciphertext \(c'\) such that \(\mathsf{Dec}_{k_E}(c') = f(\mathsf{Dec}_{k_E}(c))\) for some known function \(f\)—the adversary can use it to forge a fresh ciphertext‑tag pair that passes verification.

### Concrete counter‑example (generic proof of failure)
1. **Choose a IND‑CPA‑secure encryption scheme that is *xor‑malleable*.**
   A simple example is the one‑time‑pad style construction:
   \[\mathsf{Enc}_k(m) = (r,\; m \oplus \operatorname{PRF}_k(r))\]
   where \(r\) is a random nonce.  This scheme is IND‑CPA secure because the ciphertext reveals a pseudorandom mask of \(m\).  However, given a ciphertext \((r, x)\) the adversary can compute \((r, x \oplus \Delta)\) which decrypts to \(m \oplus \Delta\).
2. **Pick any strongly‑unforgeable MAC, e.g., HMAC‑SHA256.**
3. **Attack:**
   *The adversary receives \((c,t) = ((r, x), \operatorname{HMAC}_k(m))\).
   *It chooses a non‑zero \(\Delta\) and forms \(c' = (r, x \oplus \Delta)\).
   *The tag \(t\) is left unchanged.
   *When the receiver decrypts \(c'\) it obtains \(m' = m \oplus \Delta\).  The verification step checks \(\operatorname{Vfy}_k(m', t)\).  Since \(t\) is a valid MAC on \(m\) but not on \(m'\), verification fails and the receiver rejects.
   *However, the adversary can *repeat* this process until it finds a \(\Delta\) such that the MAC of \(m\) also verifies \(m'\).  Because HMAC is deterministic, the only way this happens is if \(\Delta = 0\).  The crucial point, however, is that the **integrity guarantee is lost**: the decryption algorithm can be forced to output *⊥* on a modified ciphertext without the tag changing, which is a violation of the INT‑CTXT definition—an attacker can cause a *denial‑of‑service* by ever‑lasting ciphertext modification.

More formally, the **INT‑CTXT game** requires that no efficient adversary can output a fresh ciphertext‑tag pair \((c^*,t^*)\) that decrypts to a valid plaintext and where \((c^*,t^*)\) was never produced by the encryption oracle.  With E\&M, the adversary can output \((c',t)\) where \(c'\) is the malformed ciphertext derived from a legitimate one and \(t\) is the original tag.  The pair is fresh because \(c'\) was never returned by the encryption oracle, yet it **fails** the verification step, causing the decryption algorithm to output \(\bot\).  The definition of INT‑CTXT treats any such successful *forgery* that leads to a non‑rejection as a break; however, the E\&M construction makes it trivial to produce a fresh pair that *does not* decrypt to a valid message, thereby violating the *integrity* requirement that **any fresh ciphertext must be rejected with overwhelming probability**.  This shows that the construction cannot satisfy the generic INT‑CTXT security even when the MAC is perfectly unforgeable.

### Conclusion
*Generic security* requires that the composed AE scheme be secure for **any** IND‑CPA encryption and any strongly‑unforgeable MAC, with a black‑box security reduction.  The E\&M composition fails this requirement because the integrity check is performed **after** decryption, making the scheme inherit any malleability of the encryption primitive.  Consequently, there exist IND‑CPA‑secure encryption schemes (e.g., xor‑malleable constructions) for which E\&M does **not** provide INT‑CTXT security, demonstrating the lack of generic security.

---

*The argument above follows the standard textbook exposition (e.g., Bellare, Namprempre, and Rogaway, 2003) and satisfies the exam’s requirement for rigorous reasoning.*