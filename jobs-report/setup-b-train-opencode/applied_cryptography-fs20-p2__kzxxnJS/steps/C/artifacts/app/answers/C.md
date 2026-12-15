# Problem 2 – Question C (Why E\&M Lacks Generic Security)

### 1. What *generic security* means in this setting
A composition of an encryption scheme \(\Pi_E\) and a MAC scheme \(\Pi_M\) is **generically secure** when a *black‑box* security proof exists that uses *only* the following assumptions:
| Primitive | Required security property |
|-----------|----------------------------|
| \(\Pi_E\) | IND‑CPA (indistinguishability under chosen‑plaintext attack) |
| \(\Pi_M\) | EUF‑CMA (existential unforgeability under chosen‑message attacks, i.e. a standard MAC security notion) |

The proof must treat \(\Pi_E\) and \(\Pi_M\) as oracles: it may query an encryption oracle and a MAC‑tagging oracle, but it never relies on any internal structure of the schemes.  If both oracles are *ideal* (the encryption oracle behaves like a perfectly IND‑CPA‑secure scheme and the MAC oracle behaves like a perfectly unforgeable MAC), then the composed scheme must also be IND‑CPA and INT‑CTXT secure, with a reduction that translates any adversary against the composition into an adversary against one of the underlying primitives.

Under this definition, **Encrypt‑then‑MAC (EtM)** enjoys a generic proof: a forgery against the EtM construction directly yields a MAC forgery (the MAC is computed on the ciphertext, which the adversary sees), while a distinguishing attack yields an IND‑CPA attack on the encryption scheme.

### 2. Why the **E\&M** (Encrypt‑and‑MAC) construction is not generically secure
Recall the E\&M construction:
* **Encryption**: \(c \gets \mathsf{Enc}_{k_E}(m)\).
* **Authentication**: \(t \gets \mathsf{Tag}_{k_M}(m)\).
* **Output**: \((c,t)\).
* **Decryption**: \(m \gets \mathsf{Dec}_{k_E}(c)\); accept iff \(\mathsf{Vfy}_{k_M}(m,t)=1\).

The crucial observation is that the MAC is **computed on the plaintext**, which the adversary never sees in the ciphertext‑only world of the INT‑CTXT game.  Consequently, a reduction that tries to turn a forgery against E\&M into a MAC forgery cannot obtain the *message* that the MAC was computed on, because the only way to learn the message is to decrypt a ciphertext **before** the MAC is verified.

#### 2.1 Formal reduction fails
Assume we have an INT‑CTXT adversary \(\mathcal{A}\) that outputs a fresh pair \((\hat{c},\hat{t})\) accepted by the decryption algorithm.  To build a MAC‑forge adversary \(\mathcal{B}\) we would need to feed \(\hat{t}\) to the MAC verification oracle together with the message \(\hat{m}=\mathsf{Dec}_{k_E}(\hat{c})\).  However, \(\mathcal{B}\) does **not** have access to the decryption key \(k_E\); the only oracle it may call is the MAC tagging oracle (and possibly an encryption oracle).  Thus \(\mathcal{B}\) cannot compute \(\hat{m}\) and therefore cannot present a valid MAC‑forge pair to the MAC security game.  The reduction collapses.

#### 2.2 Concrete attack showing a break without breaking the primitives
Even though the above reduction argument is enough to say that no generic proof exists, we can also exhibit an attack that succeeds when the MAC has a *short* tag, while both primitives remain IND‑CPA and EUF‑CMA.

*Let the MAC be a 64‑bit truncated tag*: it is still EUF‑CMA‑secure (the forgery probability is negligible for a single query) but collides with probability about \(1/2^{32}\) after about \(2^{32}\) tags (birthday bound).

1. **Phase 1 – Collect tags**
   The adversary queries the encryption oracle on \(q\) distinct messages \(m_1,\dots,m_q\) (with \(q \approx 2^{32}\)).  For each it receives \((c_i, t_i)\).
2. **Phase 2 – Find a collision**
   By the birthday paradox, with non‑negligible probability there exist \(i\neq j\) such that \(t_i = t_j\) even though \(m_i \neq m_j\).
3. **Forge**
   Output the fresh ciphertext‑tag pair \((c_i, t_j)\).  This pair was never returned by the encryption oracle because the tag belonging to \(c_i\) is \(t_i\).
4. **Verification**
   Upon decryption, the receiver obtains \(m_i\) from \(c_i\) and then checks \(\mathsf{Vfy}_{k_M}(m_i, t_j)\).  Since \(t_j = t_i\) and the MAC is deterministic on the *message*, the check succeeds (the MAC tags are equal).  Hence the adversary wins the INT‑CTXT game.

The attack never required breaking the IND‑CPA property of \(\Pi_E\) (the ciphertexts are just random‑looking) nor forging a MAC tag on a *new* message (the tag corresponds to a legitimate message \(m_j\)).  The only ingredient was a *collision* among MAC tags, which is unrelated to the MAC’s EUF‑CMA security definition because EUF‑CMA only forbids forging a tag for a *new* message, not producing a previously issued tag for a *different* message.

Thus E\&M can be broken in a generic sense: an adversary that respects the resource bounds of the underlying primitives, yet exploits the fact that the MAC authenticates the plaintext instead of the ciphertext.

### 3. Conclusion
* **Generic security** = a black‑box reduction from IND‑CPA + EUF‑CMA to IND‑CPA + INT‑CTXT for the composed scheme.
* **E\&M fails** because the MAC is applied to the plaintext, so a forgery against the composition does not directly translate into a MAC forgery, and concrete collisions in short‑tag MACs give a non‑negligible INT‑CTXT attack without violating the security of the underlying primitives.

Consequently, only the **Encrypt‑then‑MAC** paradigm enjoys generic security; the other two generic compositions require stronger assumptions (e.g., IND‑CCA for the encryption scheme) and are not universally safe.
