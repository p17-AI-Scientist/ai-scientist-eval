# Problem 2, Question C — Why E&M Is Not Generically Secure

## 1. What "Generic Security" Means

A composition of primitives is said to be **generically secure** if its security proof holds **for every** pair of schemes satisfying the assumed security properties — without making any additional assumptions about the internal structure of either primitive. Concretely, for authenticated encryption via generic composition, a construction is generically secure if the following statement is true:

> For **all** IND-CPA secure encryption schemes $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ and **all** INT-CTXT secure MAC schemes $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$, the composed scheme $\Sigma = \text{E\&M}(\Pi_E, \Pi_M)$ is AE-secure (i.e., achieves both IND-CPA and INT-CTXT simultaneously).

In other words, generic security means a **black-box proof**: the security of the composition depends only on the IND-CPA property of $\Pi_E$ and the INT-CTXT property of $\Pi_M$, and nothing else about how these schemes are implemented.

E&M is **not** generically secure because there exist specific IND-CPA encryption schemes and specific INT-CTXT MAC schemes whose E&M composition is **insecure** (specifically, it fails INT-CTXT).

---

## 2. The Problem with E&M

In E&M, the encryption and MAC are computed independently on the **plaintext**:

\[
\text{Enc}_{(k_E, k_M)}(m) = \bigl(\underbrace{\text{Enc}_{k_E}(m)}_{c},\;\underbrace{\text{Tag}_{k_M}(m)}_{\tau}\bigr),
\]

\[
\text{Dec}_{(k_E, k_M)}(c, \tau) =
\begin{cases}
\text{Dec}_{k_E}(c) & \text{if } \text{Vfy}_{k_M}(\text{Dec}_{k_E}(c),\;\tau) = 1 \\
\bot & \text{otherwise}
\end{cases}
\]

The tag $\tau$ authenticates the plaintext $m$, but it does **not** authenticate the randomness or any part of the ciphertext. If the encryption scheme is **probabilistic** (uses fresh randomness for each encryption), the same plaintext $m$ can produce different ciphertexts $c$, each with the same tag $\tau$. An adversary can exploit this to create a valid, *new* ciphertext without knowing the secret keys.

---

## 3. Counterexample: Probabilistic Encryption + Deterministic MAC

### 3.1 The encryption scheme

Let $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ be a **probabilistic** IND-CPA encryption scheme. For concreteness, consider CBC mode with a random IV under a secure block cipher $F$:

- $\text{KGen}_E$ picks a key $k_E \xleftarrow{\$} \{0,1\}^n$.
- $\text{Enc}_{k_E}(m; r)$: pad $m$, split into blocks $m_1, \dots, m_\ell$, choose IV $v \xleftarrow{\$} \{0,1\}^n$, compute $c_i = F_{k_E}(v_i \oplus m_i)$ for $i = 1, \dots, \ell$ (with $v_1 = v$ and $v_{i} = c_{i-1}$ for $i \geq 2$). Output $c = (v, c_1, \dots, c_\ell)$.
- $\text{Dec}_{k_E}(v, c_1, \dots, c_\ell)$: recover the blocks and decrypt using $F_{k_E}^{-1}$.

$\Pi_E$ is IND-CPA secure by the security of the underlying block cipher.

**Key property:** $\Pi_E$ is probabilistic — encrypting the same message $m$ with fresh randomness (different IV $v$) yields different ciphertexts $c$ with overwhelming probability.

### 3.2 The MAC scheme

Let $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be a **deterministic** INT-CTXT secure MAC scheme. For concreteness, consider HMAC:

- $\text{KGen}_M$ picks a key $k_M \xleftarrow{\$} \{0,1\}^n$.
- $\text{Tag}_{k_M}(m)$: outputs a deterministic tag $\tau$ using HMAC with key $k_M$ and input $m$.
- $\text{Vfy}_{k_M}(m, \tau)$: returns $1$ if $\tau = \text{HMAC}_{k_M}(m)$, $0$ otherwise.

$\Pi_M$ is INT-CTXT secure (strongly unforgeable) under the standard HMAC assumptions. Importantly, the MAC is **deterministic**: for the same message $m$ and key $k_M$, the tag $\tau$ is always identical.

### 3.3 The E&M Composition

The composed scheme $\Sigma = \text{E\&M}(\Pi_E, \Pi_M)$ works as:

- $\text{KGen}(1^\lambda)$: pick $(k_E, k_M) \xleftarrow{\$} \{0,1\}^n \times \{0,1\}^n$.
- $\text{Enc}_{(k_E, k_M)}(m)$: pick $r \xleftarrow{\$}$ (fresh randomness for $\Pi_E$), compute $c \leftarrow \text{Enc}_{k_E}(m; r)$, $\tau \leftarrow \text{Tag}_{k_M}(m)$, output $(c, \tau)$.
- $\text{Dec}_{(k_E, k_M)}(c, \tau)$: compute $m = \text{Dec}_{k_E}(c)$; if $\text{Vfy}_{k_M}(m, \tau) = 1$, output $m$; else output $\bot$.

### 3.4 The INT-CTXT Forgery Attack

The adversary $\mathcal{A}$ against the INT-CTXT security of $\Sigma$ proceeds as follows:

1. **Query phase:** $\mathcal{A}$ chooses any message $m_1 \in \{0,1\}^*$ and sends it to the encryption oracle.
   The oracle responds with $(c_1, \tau_1) = \bigl(\text{Enc}_{k_E}(m_1; r_1),\; \text{Tag}_{k_M}(m_1)\bigr)$.

2. **Forge phase:** $\mathcal{A}$ computes a fresh encryption of $m_1$ with independently chosen randomness:
   \[
   c_2 \leftarrow \text{Enc}_{k_E}(m_1; r_2),
   \]
   where $r_2$ is fresh randomness (e.g., a new IV). Since $\Pi_E$ is probabilistic, $c_2 \neq c_1$ with overwhelming probability (specifically, with probability $1 - 1/2^n$ where $n$ is the block size).

   $\mathcal{A}$ then outputs the forgery:
   \[
   (c^*, \tau^*) = (c_2, \tau_1).
   \]

3. **Verification:**
   - **Validity:** $\text{Dec}_{k_E}(c_2) = m_1 \neq \bot$. And $\text{Vfy}_{k_M}(m_1, \tau_1) = 1$ (since $\tau_1 = \text{Tag}_{k_M}(m_1)$ was produced by the genuine MAC). Thus the pair $(c_2, \tau_1)$ decrypts to a valid plaintext with a valid tag.
   - **Freshness:** The set $C$ of previously returned ciphertext pairs contains only $(c_1, \tau_1)$. Since $c_2 \neq c_1$ with overwhelming probability, $(c_2, \tau_1) \neq (c_1, \tau_1)$, so the forgery is **not** in $C$.

Therefore, $\mathcal{A}$ wins the INT-CTXT experiment with probability $1 - \text{negl}(\lambda)$.

\[
\text{Adv}_{\Sigma}^{\text{int-ctxt}}(\mathcal{A}) = 1 - \text{negl}(\lambda),
\]

which is **not negligible**. Hence, $\Sigma$ is **not** INT-CTXT secure.

---

## 4. Why This Counterexample Works

The attack succeeds because E&M has a fundamental design flaw when paired with a probabilistic encryption scheme:

- The **tag authenticates the plaintext** but does not bind to the **randomness** used during encryption.
- The **MAC is deterministic**, so the same plaintext always produces the same tag.
- The **encryption is probabilistic**, so the same plaintext can produce different ciphertexts.

An adversary can "re-encrypt" a known plaintext with fresh randomness, obtaining a new ciphertext paired with the same (valid) tag — a perfectly valid ciphertext that was never previously returned by the encryption oracle.

This attack requires:
1. A **probabilistic** encryption scheme (so the same plaintext yields different ciphertexts).
2. A **deterministic** MAC (so the same plaintext yields the same tag).

Both conditions are satisfied by common, widely-used schemes (e.g., CBC mode for encryption and HMAC for MAC). Since the E&M composition fails for this pair of widely-used primitives, it is **not generically secure**.

---

## 5. Why EtM Avoids This Problem

In contrast, Encrypt-then-MAC computes the tag **on the ciphertext**:

\[
\text{EtM:} \quad (c, \tau) \quad\text{where}\quad c \leftarrow \text{Enc}_{k_E}(m),\quad \tau \leftarrow \text{Tag}_{k_M}(c).
\]

Since the tag authenticates $c$ (not $m$), any change to the randomness of encryption changes $c$, which changes the tag. A re-encryption of $m$ with fresh randomness produces a different $c$ with a different $\tau$, and the pair $(c_{\text{new}}, \tau_{\text{new}})$ is still a *legitimate* output of the encryption oracle for message $m$ — but more importantly, the adversary cannot produce a forgery because the tag binds to the specific ciphertext, not just the plaintext.

This is why Bellare and Namprempre (2000) proved that **Encrypt-then-MAC** is the only generic composition that achieves both IND-CPA and INT-CTXT security under the sole assumptions that the encryption is IND-CPA and the MAC is INT-CTXT.

---

## References

1. M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among notions and analysis of the generic composition paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 531–545, 2000.
2. D. Boneh and V. Shoup, *A Graduate Course in Applied Cryptography*, 2024.
