# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question E: Key-Reuse Vulnerability in EtM with CBC-Encryption and CBC-MAC

---

### 1. The Example Construction

We consider a specific EtM instantiation where **the same key** $k$ is used for both CBC-mode encryption and CBC-MAC.

#### Component Schemes

- **CBC-encryption** $\Pi_E = (\text{KGen}, \text{Enc}, \text{Dec})$ with block cipher $E_k : \{0, 1\}^n \to \{0, 1\}^n$:

  For a single-block message $m \in \{0, 1\}^n$ and randomly chosen IV:

  $$
  \begin{aligned}
  c &= \text{Enc}_k(m; \text{IV}) = E_k(m \oplus \text{IV}) \\
  \text{Ciphertext output: } &(\text{IV}, c)
  \end{aligned}
  $$

  For two blocks $(m_1, m_2)$:

  $$
  c_1 = E_k(m_1 \oplus \text{IV}), \quad c_2 = E_k(m_2 \oplus c_1), \quad \text{ciphertext} = (\text{IV}, c_1, c_2)
  $$

- **CBC-MAC** $\Pi_M = (\text{KGen}, \text{Tag}, \text{Vfy})$ with the same key $k$:

  The tag is computed on the **entire ciphertext** $(\text{IV}, c_1, \dots, c_\ell)$:

  $$
  \begin{aligned}
  s_0 &= 0^n \\
  s_1 &= E_k(\text{IV} \oplus s_0) = E_k(\text{IV}) \\
  s_i &= E_k(c_i \oplus s_{i-1}) \quad \text{for } i = 1, \dots, \ell \\
  \text{Tag} &= s_\ell
  \end{aligned}
  $$

- **EtM composition** (using the **same key** $k$):

  $$
  \begin{aligned}
  \text{EtM.Enc}_k(m; \text{IV}) &= \big(\, (\text{IV}, c_1, \dots, c_\ell),\; \text{Tag}_k(\text{IV}, c_1, \dots, c_\ell) \,\big) \\
  \text{EtM.Dec}_k\big((\text{IV}, c_1, \dots, c_\ell), t\big) &= \begin{cases}
  \text{Dec}_k(\text{IV}, c_1, \dots, c_\ell) & \text{if } \text{Vfy}_k(\text{IV}, c_1, \dots, c_\ell, t) = \text{accept} \\
  \bot & \text{otherwise}
  \end{cases}
  \end{aligned}
  $$

#### Restricted Message Space

We restrict the message space to **single-block messages**:

$$
\mathcal{M} = \{0^n, \Delta\}
$$

where $\Delta \in \{0, 1\}^n$ and $\Delta \neq 0^n$ is a fixed, publicly known non-zero block. The padded message is a single block (no block padding needed).

---

### 2. Computing Tags for the Restricted Message Space

For a single-block message $m$ with IV:

- Ciphertext: $c = E_k(m \oplus \text{IV})$
- CBC-MAC of $(\text{IV}, c)$:

$$
\begin{aligned}
s_1 &= E_k(\text{IV} \oplus 0^n) = E_k(\text{IV}) \\
t &= E_k(c \oplus s_1) = E_k(E_k(m \oplus \text{IV}) \oplus E_k(\text{IV}))
\end{aligned}
$$

Now evaluate for each message in $\mathcal{M}$:

**For $m = 0^n$:**

$$
\begin{aligned}
c &= E_k(0^n \oplus \text{IV}) = E_k(\text{IV}) \\
t &= E_k(E_k(\text{IV}) \oplus E_k(\text{IV})) = E_k(0^n)
\end{aligned}
$$

**Key observation:** The tag $t = E_k(0^n)$ is a **constant**, independent of both the message (as long as it is $0^n$) and the IV.

**For $m = \Delta$:**

$$
\begin{aligned}
c &= E_k(\Delta \oplus \text{IV}) \\
t &= E_k(E_k(\Delta \oplus \text{IV}) \oplus E_k(\text{IV}))
\end{aligned}
$$

Since $\Delta \neq 0^n$ and $E_k$ is a pseudorandom permutation, $E_k(\Delta \oplus \text{IV}) \neq E_k(\text{IV})$ with overwhelming probability. Therefore $t \neq E_k(0^n)$ with overwhelming probability.

---

### 3. Attack on Confidentiality (IND-CPA)

#### The Attack

The adversary $\mathcal{A}$ proceeds as follows:

**Step 1 — Learning $E_k(0^n)$:**  
$\mathcal{A}$ queries the $\text{LoR}$ oracle with $(0^n, 0^n)$ (same message, so the answer is the same regardless of $b$):

$$
\mathcal{A} \xrightarrow{\text{LoR}(0^n, 0^n)} (\text{IV}_0, c_0, t_0) \quad\text{where}\quad t_0 = E_k(0^n)
$$

$\mathcal{A}$ now knows the constant tag $E_k(0^n)$.

**Step 2 — Challenge query:**  
$\mathcal{A}$ chooses the challenge pair:

$$
m_0 = 0^n, \quad m_1 = \Delta
$$

and queries:

$$
\mathcal{A} \xrightarrow{\text{LoR}(m_0, m_1)} (\text{IV}^*, c^*, t^*)
$$

**Step 3 — Distinguishing:**  
$\mathcal{A}$ checks if $t^* = t_0$:

$$
b' = \begin{cases}
0 & \text{if } t^* = t_0 \\
1 & \text{if } t^* \neq t_0
\end{cases}
$$

#### Advantage Analysis

- **If $b = 0$:** The message $0^n$ was encrypted. As shown above, $t^* = E_k(0^n) = t_0$ always. So $b' = 0 = b$. $\mathcal{A}$ is correct.
- **If $b = 1$:** The message $\Delta$ was encrypted. Then:

  $$t^* = E_k(E_k(\Delta \oplus \text{IV}^*) \oplus E_k(\text{IV}^*))$$

  For $t^* = E_k(0^n)$, we would need $E_k(\Delta \oplus \text{IV}^*) = E_k(\text{IV}^*)$, which requires $\Delta \oplus \text{IV}^* = \text{IV}^*$, i.e., $\Delta = 0^n$. But $\Delta \neq 0^n$ by construction. Since $E_k$ is a permutation:

  $$\Pr[t^* = t_0] = 0$$

  So $b' = 1 = b$. $\mathcal{A}$ is correct.

Therefore:

$$
\begin{aligned}
\Pr[b' = b] &= 1 \\
\text{Adv}^{\text{ind-cpa}}_{\text{EtM}}(\mathcal{A}) &= \Big|\, \Pr[b' = b] - \tfrac{1}{2} \,\Big| = \Big|\, 1 - \tfrac{1}{2} \,\Big| = \frac{1}{2}
\end{aligned}
$$

The advantage is **maximal** ($1/2$), meaning confidentiality is **completely broken**.

---

### 4. Attack on Integrity (INT-CTXT)

#### The Attack

The adversary $\mathcal{A}$ proceeds as follows:

**Step 1 — Query and learn $E_k(0^n)$:**  
$\mathcal{A}$ queries the $\text{Encrypt}$ oracle with $m = 0^n$:

$$
\mathcal{A} \xrightarrow{\text{Encrypt}(0^n)} (\text{IV}, c_1 = E_k(\text{IV}), t = E_k(0^n))
$$

$\mathcal{A}$ now knows $E_k(0^n) = t$.

**Step 2 — Construct a forgery:**  
$\mathcal{A}$ constructs a new ciphertext using the learned value:

$$
\begin{aligned}
\text{IV}' &= 0^n \\
c_1' &= E_k(0^n) = t \quad\text{(this is the tag value learned in Step 1)} \\
t' &= t = E_k(0^n)
\end{aligned}
$$

The new full ciphertext is $(\text{IV}', c_1') = (0^n, E_k(0^n))$.

**Step 3 — Output:**  
$\mathcal{A}$ outputs:

$$
(m^* = 0^n,\; (\text{IV}', c_1'),\; t') = (0^n,\; (0^n, E_k(0^n)),\; E_k(0^n))
$$

#### Verification

**Decryption check:**
$$
m^* \stackrel{?}{=} \text{Dec}_k(\text{IV}', c_1') = E_k^{-1}(c_1') \oplus \text{IV}' = E_k^{-1}(E_k(0^n)) \oplus 0^n = 0^n
$$
Correct: $m^* = 0^n$. ✓

**MAC verification:**
CBC-MAC of $(\text{IV}' = 0^n, c_1' = E_k(0^n))$:

$$
\begin{aligned}
s_1 &= E_k(0^n) \\
\text{computed tag} &= E_k(c_1' \oplus s_1) = E_k(E_k(0^n) \oplus E_k(0^n)) = E_k(0^n) = t'
\end{aligned}
$$
The computed tag equals $t'$. ✓

**Freshness check:**  
The pair $(m^*, (\text{IV}', c_1')) = (0^n, (0^n, E_k(0^n)))$ was not returned by the $\text{Encrypt}$ oracle, which returned $(0^n, (\text{IV}, E_k(\text{IV})))$ where $\text{IV}$ was chosen by the challenger. Since $\text{IV}$ is a uniformly random $n$-bit string:

$$
\Pr[\text{IV} = 0^n] = \frac{1}{2^n}
$$

If $\text{IV} \neq 0^n$ (which holds with probability $1 - 2^{-n}$), the forgery is fresh.

#### Advantage Analysis

$$
\begin{aligned}
\text{Adv}^{\text{int-ctxt}}_{\text{EtM}}(\mathcal{A}) &= \Pr[\text{valid fresh forgery}] \\
&\geq 1 - 2^{-n}
\end{aligned}
$$

This advantage is **non-negligible** (essentially 1), meaning integrity is **completely broken**. The adversary succeeds after just **one** encryption query.

---

### 5. Why the Attack Works

The attack exploits the **structural vulnerability** created by key reuse between CBC-encryption and CBC-MAC:

1. The CBC-MAC tag for $m = 0^n$ is always $E_k(0^n)$, a constant independent of the IV.
2. The tag value $E_k(0^n)$, once learned from any query, can be **repurposed as a ciphertext block** $E_k(0^n)$, because it is literally the output of $E_k$ applied to $0^n$.
3. The tag $E_k(0^n)$ also serves as a **valid CBC-MAC tag** for the ciphertext $(0^n, E_k(0^n))$, because CBC-MAC of this pair computes to $E_k(0^n)$ as well.

This "cross-reuse" of the block cipher output — using the MAC tag as a ciphertext block and reusing the tag value as a MAC tag for a different ciphertext — is only possible because both the encryption and the MAC use the **same key** and the **same block cipher primitive**. In a generically secure EtM construction, the MAC key is independent of the encryption key, preventing this cross-reuse.

---

### 6. Summary of Results

| Notion | Attack | Adversary Advantage |
|--------|--------|-------------------|
| **IND-CPA** | Tag for $0^n$ is constant $E_k(0^n)$; tag for $\Delta$ differs | $\frac{1}{2}$ (maximal) |
| **INT-CTXT** | Tag $E_k(0^n)$ is repurposed as ciphertext block $(0^n, E_k(0^n))$ with same tag | $1 - 2^{-n} \approx 1$ |

Both confidentiality and integrity are broken with negligible computational effort (one or two queries). This demonstrates that EtM is **not secure under key reuse**, even though it is generically secure when the encryption and MAC use independent keys.

---

### 7. Component Security Assumptions

We do not need to prove the security of the components, but we note:

- **CBC-encryption with a secure PRP** is IND-CPA secure when IVs are chosen independently and uniformly. The block cipher $E_k$ is assumed to be a secure PRP, and standard CBC-encryption with random IVs preserves IND-CPA.

- **CBC-MAC with a secure PRP** is SUF-CMA secure for fixed-length messages (which is our case, as all ciphertexts have the same structure: two blocks). The block cipher $E_k$ is assumed to be a secure PRP.

The attack above works **despite** both components being individually secure — it is the **key reuse** that creates the vulnerability.
