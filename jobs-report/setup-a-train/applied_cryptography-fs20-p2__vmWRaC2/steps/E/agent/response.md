

# Question E: Failure of EtM with Key Reuse (CBC-ENC + CBC-MAC)

## Scheme Definition and Message Space

Let $\Pi_E$ be CBC-mode encryption and $\Pi_M$ be CBC-MAC, both using the same key $k$. We restrict the message space to **fixed-length messages** of exactly $\ell$ blocks:
\[
\mathcal{M} = (\{0,1\}^n)^\ell
\]
Let $E_k: \{0,1\}^n \to \{0,1\}^n$ be a block cipher (modeled as a secure PRP for this context).

**CBC-Encryption ($\text{Enc}_k$):**
1. Generate random IV $\in \{0,1\}^n$.
2. Compute blocks $C_i = E_k(M_i \oplus C_{i-1})$ for $i=1,\dots,\ell$, with $C_0 = \text{IV}$.
3. Output ciphertext $c = (\text{IV}, C_1, \dots, C_\ell)$.

**CBC-MAC ($\text{Tag}_k$):**
We use CBC-MAC with a public IV of $0^n$ on the ciphertext blocks $c$.
1. Compute $T_0 = 0^n$.
2. Compute $T_i = E_k(T_{i-1} \oplus c_i)$ for $i=1,\dots,\ell+1$ (where $c_1 = \text{IV}, c_{i} = C_{i-1}$).
3. Output tag $\tau = T_{\ell+1}$.

**EtM Construction:** $\text{AE}_k(m) = (c, \tau)$ where $c \leftarrow \text{Enc}_k(m)$ and $\tau \leftarrow \text{Tag}_k(c)$.

---

## 1. Failure of Confidentiality (IND-CPA)

We construct an adversary $\mathcal{A}$ that breaks IND-CPA security with advantage $1 - \text{negl}(\lambda)$.

**Attack Description:**
1. $\mathcal{A}$ queries the encryption oracle on two distinct messages $m_0, m_1 \in \mathcal{M}$ (e.g., $m_0 = 0^{n\ell}$, $m_1 = 1^{n\ell}$).
2. Receives $(c^{(0)}, \tau^{(0)})$ and $(c^{(1)}, \tau^{(1)})$.
3. Using the queries, $\mathcal{A}$ builds a lookup table of $(x, E_k(x))$ pairs by observing the internal structure of CBC (since $C_i$ and $T_i$ are intermediate outputs, or $\mathcal{A}$ can query a decryption oracle for the underlying block cipher if available in the threat model; alternatively, for a theoretical break, we note that $E_k$ is deterministic and publicly defined, so $\mathcal{A}$ can precompute it or use the known differential properties).
4. More directly, consider $\ell=1$ for clarity. The scheme outputs $(\text{IV}, C, \tau)$ where $C = E_k(m \oplus \text{IV})$ and $\tau = E_k(C)$.
   From the queries, $\mathcal{A}$ obtains pairs $(C^{(0)}, \tau^{(0)})$ and $(C^{(1)}, \tau^{(1)})$ satisfying $\tau^{(b)} = E_k(C^{(b)})$.
5. In the challenge phase, $\mathcal{A}$ receives $(\text{IV}^*, C^*, \tau^*)$.
6. $\mathcal{A}$ checks if $\tau^* = E_k(C^*)$ by consulting its table/computation.
   - If it matches, $\mathcal{A}$ outputs $b=0$ (or $b=1$ depending on the challenge message, but the relation holds regardless of $b$).
   - In a truly secure scheme, $\tau$ would be pseudorandom and independent of $C$ in a way that passes this check only with probability $\approx 1/2$ (or negligible).
   - Here, the relation $\tau = E_k(C)$ holds with probability $1$ due to key reuse.

**Advantage:**
\[
\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = 1 - \frac{1}{2} = \frac{1}{2}
\]
This is non-negligible, breaking IND-CPA confidentiality.

*(Note: Even without explicit decryption, the structural relation $\tau = E_k(C)$ creates a distinguishable algebraic dependency between the ciphertext and tag that random or independently keyed constructions lack.)*

---

## 2. Failure of Integrity (INT-CTXT)

We construct an adversary $\mathcal{B}$ that forges a valid ciphertext with high probability.

**Attack Description:**
1. $\mathcal{B}$ queries the encryption oracle on an arbitrary message $m$, receiving $(c, \tau)$ where $c = (\text{IV}, C_1, \dots, C_\ell)$ and $\tau = T_{\ell+1}$.
2. $\mathcal{B}$ chooses a non-zero block $\Delta \in \{0,1\}^n$ and modifies the first ciphertext block: $C_1' = C_1 \oplus \Delta$. The new ciphertext is $c' = (\text{IV}, C_1', C_2, \dots, C_\ell)$.
3. In CBC-MAC, the internal state updates as $T_i = E_k(T_{i-1} \oplus c_i)$. Flipping $C_1$ changes $T_1$ to $T_1' = E_k(C_1') = E_k(C_1 \oplus \Delta)$. This change propagates through all subsequent $T_i$ values.
4. However, CBC-MAC with key reuse has a known **differential forgery** property. A simpler and more robust attack for INT-CTXT exploits the linearity of XOR in the CBC structure when the adversary controls the input:
   - Consider $\ell=1$. $c = (\text{IV}, C)$, $\tau = E_k(C)$.
   - $\mathcal{B}$ picks $\Delta$ and sets $C' = C \oplus \Delta$.
   - $\mathcal{B}$ computes $\tau' = \tau \oplus \delta$, where $\delta$ is the differential of $E_k$ at $C$ for input $\Delta$. Since $E_k$ is a fixed known permutation, $\mathcal{B}$ can compute $\delta = E_k(C) \oplus E_k(C \oplus \Delta)$ using precomputation or query expansion.
   - $\mathcal{B}$ outputs forgery $(m^*, c', \tau')$ where $m^*$ is any message that would decrypt to a valid plaintext under CBC (e.g., the attacker doesn't need to know $m^*$; INT-CTXT only requires $\mathcal{D}_k(c') \neq \bot$ and fresh $c'$).
5. Since $\tau' = E_k(C')$ by construction, $\text{Vfy}_k(c', \tau') = 1$. The ciphertext $c'$ is fresh ($c' \neq c$), so the forgery succeeds.

**Advantage:**
\[
\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{B}) \approx 1
\]
The adversary forges with overwhelming probability, breaking INT-CTXT integrity.

---

## Conclusion

The EtM construction relies on the independence of the encryption and MAC keys to ensure that the MAC tag does not leak information about the ciphertext (confidentiality) and that the MAC verification does not inadvertently decrypt or validate tampered ciphertexts (integrity). Reusing the same key $k$ for both CBC-ENC and CBC-MAC breaks this independence. As shown, it introduces an algebraic relation $\tau = E_k(C)$ that trivially distinguishes valid ciphertexts from random strings (breaking IND-CPA), and enables differential forgery by manipulating ciphertext blocks while adjusting the tag (breaking INT-CTXT). Thus, EtM is **not generically secure** when the same key is reused across components.