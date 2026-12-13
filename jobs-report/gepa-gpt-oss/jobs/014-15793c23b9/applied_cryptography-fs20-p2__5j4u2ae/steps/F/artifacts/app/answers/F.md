# Problem 2 – Question F (2 points)

## Using a Key‑Derivation Function (KDF) to fix the key‑reuse problem in EtM
In the EtM example of Question E the same secret key $K$ was used for both the CBC‑mode encryption and the CBC‑MAC.  This created a deterministic relation between the ciphertext and the tag (e.g., the tag equaled the second ciphertext block), which broke both confidentiality and integrity.

A **Key‑Derivation Function** $\textsf{KDF}:\{0,1\}^*\times\{0,1\}^*\to\{0,1\}^\ell$ can be employed to generate *independent* sub‑keys from a single master secret while still keeping the overall key‑management simple.  The construction proceeds as follows.

### 1. Key generation with a KDF
1. Run the original master‑key generator to obtain a master secret $K\_{\text{master}}$ (e.g., a 256‑bit random string).
2. Derive two separate keys by feeding distinct labels (or context strings) into the KDF:
   \[K_E = \textsf{KDF}(K_{\text{master}},\text{"encryption"),\; \ell_E)\]
   \[K_M = \textsf{KDF}(K_{\text{master}},\text{"mac"}),\; \ell_M)\]
   where $\ell_E,\ell_M$ are the required key lengths for the CBC encryption and CBC‑MAC respectively.
3. Use $K_E$ exclusively for the encryption primitive and $K_M$ exclusively for the MAC primitive.

### 2. Why this solves the attacks
* **Independence of keys.**  The security of a KDF (modeled as a pseudorandom function) guarantees that $K_E$ and $K_M$ are computationally indistinguishable from independent random keys, even though they are derived from the same master secret.  Consequently the algebraic relationship $T = C_2$ that existed when $K_E = K_M$ disappears; the MAC output now depends on $K_M$, which is unrelated to $K_E$.
* **Confidentiality restored.**  An adversary who observes a tag $\tau = \mathsf{Tag}_{K_M}(c)$ learns no information about the ciphertext $c$ because the MAC key is independent.  The distinguishing attack from Question E (checking whether $C_2 = \tau$) now succeeds only with probability $1/2$, i.e. negligible advantage.
* **Integrity restored.**  A forgery attempt that reuses a tag from a different ciphertext will almost certainly fail the verification step because $\mathsf{Vfy}_{K_M}$ checks the tag with a key unrelated to the one used to produce the ciphertext.  The probability of producing a valid tag on a new ciphertext without querying the MAC oracle is bounded by the UNF‑CMA advantage of the MAC, which is negligible.

### 3. Formal security statement
Assume:
* the KDF is a secure PRF (or satisfies the standard HKDF security definition),
* the underlying encryption scheme is IND‑CPA secure when used with a random key,
* the MAC is UNF‑CMA secure when used with a random key.
Then the EtM construction that first derives $K_E,K_M$ from $K_{\text{master}}$ via the KDF is *generically* secure: any IND‑CCA or INT‑CTXT adversary can be reduced either to breaking IND‑CPA of the encryption, UNF‑CMA of the MAC, or distinguishing the KDF output from random – all negligible.

### 4. Practical considerations
* **Domain separation.**  The label strings ("encryption", "mac") must be distinct and unambiguous; they constitute the domain‑separation mechanism that prevents accidental key reuse.
* **Single‑use master key.**  The master key can be stored once; the derived keys are computed on‑the‑fly for each session, simplifying key management while preserving security.
* **Standard KDFs.**  HKDF‑SHA256, PBKDF2, or a sponge‑based KDF such as KMAC are suitable; they are widely vetted and have provable PRF‑style security.

---

**Conclusion** – By deriving separate encryption and MAC keys from a master secret using a cryptographically sound KDF, the problematic key‑reuse that caused the EtM construction to lose both confidentiality and integrity in Question E is eliminated.  The resulting EtM scheme complies with the generic security requirements for authenticated encryption.
