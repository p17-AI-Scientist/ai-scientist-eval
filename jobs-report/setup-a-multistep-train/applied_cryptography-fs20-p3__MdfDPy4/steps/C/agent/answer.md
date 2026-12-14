# Problem 3 – Question C  

## Deterministic encryption ⇒ no IND‑CCA security  

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme whose encryption algorithm \(\mathsf{Enc}\) is **deterministic**: for a fixed public key \(\mathsf{pk}\) and a plaintext \(m\) there is exactly one ciphertext  

\[
c=\mathsf{Enc}_{\mathsf{pk}}(m).
\]

### 1.  Determinism leaks equality of messages  

Because encryption is a function, for any two messages \(m_0,m_1\) we have  

\[
\mathsf{Enc}_{\mathsf{pk}}(m_0)=\mathsf{Enc}_{\mathsf{pk}}(m_1)
\iff m_0=m_1 .
\]

Hence the mapping is **injective**.  Consequently, an adversary that ever sees a ciphertext can test whether it encrypts a given candidate plaintext simply by recomputing the deterministic encryption of that candidate and checking equality.

### 2.  Simple IND‑CCA distinguishing attack  

Consider the IND‑CCA game.  
The adversary \(\mathcal{A}\) proceeds as follows (the running time is polynomial, and it makes only one decryption query, so \(q_{d}=1\)):

1. **Setup.**  \(\mathcal{A}\) receives the public key \(\mathsf{pk}\).  
2. **Choose messages.**  \(\mathcal{A}\) selects any two distinct messages \(m_0\neq m_1\) of equal length.  
3. **Challenge.**  The challenger encrypts the hidden bit \(b\) and returns  

   \[
   c^{*}= \mathsf{Enc}_{\mathsf{pk}}(m_b).
   \]

4. **Distinguish.**  \(\mathcal{A}\) computes  

   \[
   c_0:=\mathsf{Enc}_{\mathsf{pk}}(m_0),\qquad
   c_1:=\mathsf{Enc}_{\mathsf{pk}}(m_1)
   \]

   (possible because \(\mathsf{Enc}\) is public and deterministic).  
   Since the encryption is injective, exactly one of the equalities  

   \[
   c^{*}=c_0\quad\text{or}\quad c^{*}=c_1
   \]

   holds.  \(\mathcal{A}\) outputs \(\hat b=0\) if \(c^{*}=c_0\) and \(\hat b=1\) otherwise.

5. **Result.**  The adversary never asks the decryption oracle (or may ask a dummy query on any unrelated ciphertext), so the game rules are respected.

Because the equality test is **always correct**, we have  

\[
\Pr[\hat b = b]=1 .
\]

Thus  

\[
\operatorname{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi}(\mathcal{A}) = |1-1/2| = \tfrac{1}{2},
\]

which is a *non‑negligible* advantage.  Consequently the scheme cannot be \((q_{d},t,\epsilon)\)-IND‑CCA secure for any negligible \(\epsilon\).

### 3.  General conclusion  

The indistinguishability requirement demands that the adversary’s view of a ciphertext give no information about which of two equal‑length messages was encrypted, even when the adversary can query a decryption oracle on *any other* ciphertext.  Deterministic encryption violates this requirement because the ciphertext itself is a deterministic function of the plaintext, allowing the adversary to recover the plaintext (or at least to test candidate plaintexts) without any decryption queries.  Hence **any PKE scheme with deterministic encryption is impossible to be IND‑CCA secure**.
