# Question D – Sketch Proof of Generic Security of Encrypt‑then‑MAC (EtM)

**Claim.**  Let \(\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})\) be a symmetric encryption scheme that is **IND‑CPA** secure and let \(\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})\) be a MAC that is **strongly unforgeable under chosen‑message attacks** (UF‑CMA).  Define the Encrypt‑then‑MAC construction \(\Pi_{EtM}\) as:

*Key generation*:
\[ (k_E, k_M) \leftarrow (\text{KGen}_E(), \text{KGen}_M()) \]

*Encryption* on a message \(m\) (and optional associated data \(ad\)):
1. \(c \leftarrow \text{Enc}_{k_E}(m, ad)\)
2. \(t \leftarrow \text{Tag}_{k_M}(c, ad)\)
3. Output ciphertext‑tag pair \((c, t)\).

*Decryption* on a pair \((c, t)\):
1. Verify \(\text{Vfy}_{k_M}(c, ad, t)\).  If verification fails output \(\perp\).
2. Otherwise output \(m \leftarrow \text{Dec}_{k_E}(c, ad)\).

We prove that \(\Pi_{EtM}\) is an **authenticated‑encryption (AE)** scheme, i.e. it satisfies both IND‑CPA (in fact IND‑CCA) confidentiality and INT‑CTXT integrity, *for any* encryption and MAC satisfying the stated assumptions.  This is the notion of **generic security**.

---

## 1. Confidentiality (IND‑CCA) via reduction to IND‑CPA

### Game transformation
The IND‑CCA game for \(\Pi_{EtM}\) gives the adversary access to
* an encryption oracle \(\mathcal{O}_E(m,ad)\) that returns \((c,t)\), and
* a decryption oracle \(\mathcal{O}_D(c',t')\) that returns \(\perp\) unless the tag verifies, in which case it returns the decrypted plaintext.

Because the decryption algorithm **first verifies the MAC**, any decryption query with an invalid tag is rejected without invoking \(\text{Dec}\).  Therefore a successful decryption query must contain a *valid* tag for the supplied ciphertext.

### Reduction
Assume there exists a PPT adversary \(\mathcal{A}\) that wins the IND‑CCA game with non‑negligible advantage \(\epsilon\).  We build a PPT adversary \(\mathcal{B}\) that breaks the IND‑CPA security of \(\Pi_E\) with advantage roughly \(\epsilon\):

1. \(\mathcal{B}\) receives a challenge encryption key \(k_E\) from the IND‑CPA challenger and generates its own MAC key \(k_M \leftarrow \text{KGen}_M()\).
2. It forwards all encryption queries of \(\mathcal{A}\) to the IND‑CPA challenger: for a query \((m_0,m_1,ad)\) it asks the challenger for the encryption of \(m_b\) (the hidden bit) under \(k_E\) and receives \(c\).  It then computes \(t = \text{Tag}_{k_M}(c,ad)\) and returns \((c,t)\) to \(\mathcal{A}\).
3. For a decryption query \((c',t')\) from \(\mathcal{A}\), \(\mathcal{B}\) first checks the MAC using \(k_M\).  If verification fails, it returns \(\perp\) (exactly as the real decryption would).  If verification succeeds, then \(c'\) must be a ciphertext that the IND‑CPA challenger has never encrypted (otherwise \(\mathcal{A}\) would have produced a forgery, contradicting UF‑CMA as we argue later).  In this case \(\mathcal{B}\) aborts and returns \(\perp\).  This behaviour matches the IND‑CCA game because any decryption query with a fresh, correctly‑tagged ciphertext would constitute a successful forgery against the MAC, which is negligible.
4. When \(\mathcal{A}\) finally outputs its guess bit \(b'\), \(\mathcal{B}\) outputs the same bit as its own guess in the IND‑CPA game.

If \(\mathcal{A}\) distinguishes the real and random worlds, then the ciphertext \(c\) it receives must conceal the underlying bit \(b\).  Because the MAC is deterministic given \(c\), the tag does not leak additional information.  Hence \(\mathcal{B}\) distinguishes the IND‑CPA challenge with advantage at least \(\epsilon\) (up to a negligible loss due to the unlikely event of a MAC forgery).  This contradicts IND‑CPA security unless \(\epsilon\) is negligible.

Consequently, under IND‑CPA encryption and UF‑CMA MAC, \(\Pi_{EtM}\) achieves IND‑CCA confidentiality.

---

## 2. Integrity (INT‑CTXT) via reduction to MAC unforgeability

### Intuition
A forgery against \(\Pi_{EtM}\) consists of a fresh pair \((c^*, t^*)\) that passes verification and was never output by the encryption oracle.  Because verification checks the MAC *before* decryption, the only way to succeed is to produce a **valid tag** for a ciphertext that the adversary has not seen.

### Reduction
Suppose there exists a PPT adversary \(\mathcal{A}\) that wins the INT‑CTXT game for \(\Pi_{EtM}\) with advantage \(\delta\).  We construct a PPT forger \(\mathcal{F}\) against the MAC \(\Pi_M\):

1. \(\mathcal{F}\) receives a MAC key \(k_M\) from the MAC challenger.
2. It runs \(\mathcal{A}\) and supplies it with an encryption oracle built from the *real* encryption scheme \(\Pi_E\) (using a freshly generated \(k_E\)).  For each encryption query \((m,ad)\), \(\mathcal{F}\) computes \(c = \text{Enc}_{k_E}(m,ad)\) and then asks the MAC challenger for a tag \(t = \text{Tag}_{k_M}(c,ad)\).  It returns \((c,t)\) to \(\mathcal{A}\).
3. When \(\mathcal{A}\) finally outputs a candidate forgery \((c^*, t^*)\), \(\mathcal{F}\) forwards \((c^*, t^*)\) to the MAC challenger as its own forgery attempt.

Because \(\mathcal{A}\) never saw the tag \(t^*\) for \(c^*\) from the encryption oracle (the pair is fresh), the MAC challenger will accept the forgery precisely when \(\mathcal{A}\) succeeds.  Hence \(\mathcal{F}\) wins the UF‑CMA game with advantage \(\delta\).

Therefore, if the MAC is strongly unforgeable (UF‑CMA), any successful INT‑CTXT adversary against \(\Pi_{EtM}\) would break the MAC security, which is negligible.  So \(\Pi_{EtM}\) enjoys INT‑CTXT security.

---

## 3. Putting the two together – AE security
The definition of an AE scheme requires that **both** confidentiality (IND‑CPA or IND‑CCA) and integrity (INT‑CTXT) hold simultaneously.  From the two reductions we have shown:
* Confidentiality: IND‑CCA of \(\Pi_{EtM}\) follows from IND‑CPA of \(\Pi_E\) and UF‑CMA of \(\Pi_M\).
* Integrity: INT‑CTXT of \(\Pi_{EtM}\) follows from UF‑CMA of \(\Pi_M\) alone (the encryption scheme is irrelevant for integrity).

Hence for *any* encryption scheme that is IND‑CPA and any MAC that is strongly UF‑CMA, the EtM composition is an authenticated‑encryption scheme.  This universality—that the security proof does not rely on any particular structure of the primitives—constitutes **generic security**.

---

## 4. Security assumptions summary
| Component | Required security property |
|-----------|----------------------------|
| Encryption \(\Pi_E\) | IND‑CPA (indistinguishability under chosen‑plaintext attacks). |
| MAC \(\Pi_M\) | Strong unforgeability under chosen‑message attacks (UF‑CMA). |

No additional assumptions (e.g., ciphertext‑integrity of the encryption scheme) are needed.  Independent keys \((k_E, k_M)\) must be used.

---

## 5. Conclusion
Under the minimal, standard assumptions above, the Encrypt‑then‑MAC construction is **generically secure**: any IND‑CPA encryption combined with any UF‑CMA MAC yields a scheme that simultaneously provides confidentiality (even against chosen‑ciphertext attacks) and integrity of ciphertexts.  This makes EtM the preferred generic method for building authenticated encryption from separate primitives.
