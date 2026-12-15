# Question C – Why Encrypt‑and‑MAC is *not* generically secure

## 1. What “generic security” means
In the study of composition theorems for **authenticated encryption (AE)** we speak of a *generic* result when the theorem holds **for every** pair of primitives that satisfy only their *individual* security definitions, **without any additional structural assumptions**.

Formally, let
- \(\mathcal{E}= (KGen_E,\;Enc,\;Dec)\) be a symmetric encryption scheme that is **IND‑CPA secure** (indistinguishability under chosen‑plaintext attacks).
- \(\mathcal{M}= (KGen_M,\;Tag,\;Vfy)\) be a MAC that is **strongly unforgeable**.
A composition method \(\mathcal{C}\) (e.g., EtM, MtE, E&M) is *generically secure* if the following holds:
> For **any** encryption scheme \(\mathcal{E}\) that is IND‑CPA secure and **any** MAC \(\mathcal{M}\) that is strongly unforgeable, the constructed scheme \(\mathcal{C}(\mathcal{E},\mathcal{M})\) is a secure AE scheme, i.e. it satisfies both IND‑CPA and INT‑CTXT (or equivalently IND‑CCA) with only a negligible loss in advantage.
In other words, the proof does **not** rely on the internal representation of ciphertexts, on the presence of a nonce, or on any particular algebraic property of the encryption algorithm.  The composition must work *as a black‑box* transformation.

## 2. The Encrypt‑and‑MAC (E&M) construction
The textbook definition of E&M (the insecure variant) is:
1. Generate independent keys \(k_E \leftarrow KGen_E\) and \(k_M \leftarrow KGen_M\).
2. On input message \(m\):
   - Compute the ciphertext \(c \leftarrow Enc_{k_E}(m; r)\).
   - Compute a MAC on the **plaintext**: \(t \leftarrow Tag_{k_M}(m)\).
   - Output the pair \((c, t)\).
3. On receiving \((c, t)\):
   - Decrypt \(m \leftarrow Dec_{k_E}(c)\).
   - Verify the tag: if \(Vfy_{k_M}(m, t) = \text{false}\) output \(\bot\); otherwise output \(m\).

The crucial point is that **decryption is performed *before* the integrity check**.

## 3. Why E&M fails to be generically secure
### 3.1. The attack model
To show a lack of generic security we exhibit a concrete *adversary* \(\mathcal{A}\) that, given any IND‑CPA encryption scheme \(\mathcal{E}\) that is *malleable*, can break the INT‑CTXT (or IND‑CCA) security of the E&M composition, despite the MAC being strongly unforgeable.
A *malleable* encryption scheme is one for which an efficient algorithm \(\mathcal{F}\) exists such that, from a ciphertext \(c\) encrypting \(m\), \(\mathcal{F}(c)\) produces a *different* ciphertext \(c'\) whose decryption yields a related plaintext \(m'\) (for example, flipping a bit of the plaintext).
A classic example is CBC mode with a random IV where the adversary can flip bits of the IV to flip the corresponding bits of the first plaintext block after decryption.

### 3.2. Forgery‑type attack on INT‑CTXT
Consider the following PPT adversary \(\mathcal{A}\):
1. Query the encryption oracle on a chosen message \(m\) and obtain \((c, t)\).
2. Compute \(c' = \mathcal{F}(c)\) using the malleability algorithm of \(\mathcal{E}\).  By definition \(Dec_{k_E}(c') = m' \neq m\) and \(m'\) is *predictable* from \(m\) (e.g., the first plaintext block is XORed with a known delta).
3. Output the pair \((c', t)\) as a *forgery* for the INT‑CTXT game.

Why does \((c', t)\) win?
- The verification step first decrypts \(c'\) to obtain \(m'\).
- The tag \(t\) is still the MAC of the original plaintext \(m\). Because the MAC is **strongly unforgeable**, the adversary cannot produce a fresh valid tag for \(m'\).  However, the INT‑CTXT game declares a win **only if the decryption does *not* output \(\bot\)**.  The decryption succeeds (it returns \(m'\)), and the subsequent MAC verification *fails*, causing the scheme to output \(\bot\).  In the standard INT‑CTXT definition the adversary *wins* only when the challenger outputs 1, i.e., when a forged ciphertext decrypts to a *valid* plaintext (non‑\(\bot\)).  Our construction therefore does **not** win the integral‑forgery game directly.

The real break comes from the **IND‑CCA** viewpoint.  The adversary can use the decryption oracle (which is part of the IND‑CCA game) to distinguish encryptions:
- After receiving a challenge ciphertext \(c^*\) (without tag), the adversary computes a malleable variant \(c' = \mathcal{F}(c^*)\) and queries the decryption oracle on \((c', t^*)\), where \(t^*\) is the tag that accompanied the challenge (the challenger would give the tag in the E&M scheme).  The oracle first decrypts to a related plaintext \(m'\) and then checks the tag, which will *fail* with overwhelming probability.  The response \(\bot\) (or a timing difference) leaks that the decryption was performed – a characteristic that does **not** occur in a true CCA‑secure AE scheme.
- By repeating the malleability operation with different deltas, the adversary can learn exact bit‑wise information about the unknown challenge plaintext, breaking IND‑CPA (hence IND‑CCA) of the composition.
Thus, even though the MAC is unforgeable, the *ordering* of operations gives the adversary a decryption‑oracle side‑channel that undermines ciphertext authenticity.

### 3.3. Formal separation argument
Let \(\mathcal{E}\) be any IND‑CPA encryption scheme that is *not* CCA‑secure (e.g., CBC with random IV).  There exists an IND‑CCA adversary \(\mathcal{A}_{\text{CCA}}\) that wins with non‑negligible advantage against \(\mathcal{E}\) by exploiting malleability.
Construct a new adversary \(\mathcal{A}'\) against the E&M composition as follows:
- \(\mathcal{A}'\) runs \(\mathcal{A}_{\text{CCA}}\) as a subroutine, using the *encryption oracle* of the E&M scheme to obtain ciphertext‑tag pairs, and feeding the ciphertexts (ignoring the tags) to \(\mathcal{A}_{\text{CCA}}\).
- Whenever \(\mathcal{A}_{\text{CCA}}\) makes a decryption query on a ciphertext \(c\), \(\mathcal{A}'\) forwards the query to the E&M decryption oracle **with the original tag** attached (the tag that belongs to the original challenge ciphertext).  Because decryption occurs before verification, the E&M oracle will return the decrypted plaintext (or \(\bot\) only after MAC failure).  The returned plaintext is exactly what \(\mathcal{A}_{\text{CCA}}\) expects from a CCA‑oracle.
- Since the MAC verification happens *after* the plaintext is revealed, the tag does not affect the answer returned to \(\mathcal{A}_{\text{CCA}}\).
Consequently, \(\mathcal{A}'\) wins the IND‑CCA game against the E&M construction with the same advantage as \(\mathcal{A}_{\text{CCA}}\), which is non‑negligible.
Because the existence of such an \(\mathcal{A}_{\text{CCA}}\) is guaranteed for any encryption scheme that lacks ciphertext integrity, **E&M cannot be generically secure**: its security depends on extra properties of \(\mathcal{E}\) (namely CCA security), not merely on IND‑CPA.

## 4. Conclusion
*Generic security* requires a composition to turn **any** IND‑CPA encryption and any strongly unforgeable MAC into a fully secure AE scheme.  The Encrypt‑and‑MAC construction fails this requirement because decryption is performed before integrity verification, allowing an adversary to exploit malleability of the underlying encryption and obtain decryption‑oracle information.  Therefore E&M is not generically secure; its security can only be guaranteed for a restricted class of encryption schemes (those already providing ciphertext authenticity), unlike the Encrypt‑then‑MAC paradigm which enjoys a black‑box generic security theorem.