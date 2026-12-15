# Problem 2, Question E — Same-Key EtM with CBC-Enc and CBC-MAC is Insecure

## Setup

Let $E_k:\{0,1\}^n\to\{0,1\}^n$ be a secure block cipher (PRP) keyed by $k\xleftarrow{\$}\{0,1\}^n$.

We define two component schemes using the **same key** $k$:

- **$\mathcal{SE}$ = CBC-Encrypt with a random IV.**
- **$\mathcal{MAC}$ = CBC-MAC for fixed-length (2-block) messages.**

Both use key $k$. The composed EtM scheme $\mathcal{AE}_{\text{same-key}}$ uses $(k,k)$ as its key pair.

### Message Space

We restrict to exactly two $n$-bit blocks:
$$\mathcal{M}=\{0,1\}^{2n}.$$
Any $M\in\mathcal{M}$ is $M=M_1\|M_2$ with $M_i\in\{0,1\}^n$. We denote the all-zero $n$-bit block as $\mathbf{0}$.

### CBC-Encrypt (random IV)

For $M=M_1\|M_2$ and $IV\xleftarrow{\$}\{0,1\}^n$:
$$C_1=E_k(M_1\oplus IV),\qquad C_2=E_k(M_2\oplus C_1).$$
Output $C=C_1\|C_2$.

### CBC-MAC (2-block, fixed initial value $\mathbf{0}$)

For $X=X_1\|X_2$:
$$T_1=E_k(X_1),\qquad T_2=E_k(X_2\oplus T_1).$$
Output $\tau=T_2$.

### The EtM Scheme

- **$\mathsf{Enc}_k(M)$**: $C\leftarrow\text{CBC-Enc}_k(M)$, then $\tau\leftarrow\text{CBC-MAC}_k(C)$, output $(C,\tau)$.
- **$\mathsf{Dec}_k(C,\tau)$**: Verify $\tau$ with CBC-MAC; if invalid output $\bot$; otherwise decrypt $C$ with CBC-Dec.

### Component Security

Under the PRP assumption on $E_k$:

1. **CBC-Encrypt with random IV is IND-CPA secure.** Standard result: the random IV ensures randomized ciphertexts, and a PRP-switching argument bounds the distinguishing advantage.
2. **CBC-MAC for fixed 2-block messages is EUF-CMA secure.** Well-known result for fixed-length messages under the PRP assumption.

Despite both components being individually secure, **using the same key $k$ for both breaks AE security of EtM**.

---

## The Root Cause: A Critical Collision

The attack exploits the algebraic structure shared by CBC-Encrypt and CBC-MAC when using the same key.

**Key observation:** For any message $M=M_1\|M_2$, the CBC-MAC tag is $\tau=\text{CBC-MAC}_k(M)=E_k(M_2\oplus E_k(M_1))$.

In CBC-Encrypt with a random IV, the first ciphertext block is $C_1=E_k(M_1\oplus IV)$. The second is $C_2=E_k(M_2\oplus C_1)$.

The critical property we exploit is: if we choose messages with $M_2 = \mathbf{0}$, then:

- **CBC-MAC of $M_1\|\mathbf{0}$**: $\tau = E_k(\mathbf{0}\oplus E_k(M_1)) = E_k(E_k(M_1))$.
- **CBC-Encrypt of $M_1\|\mathbf{0}$**: $C_1=E_k(M_1\oplus IV)$, $C_2=E_k(\mathbf{0}\oplus C_1)=E_k(C_1)$.

Now set $M^* = M^*_1\|\mathbf{0}$ where $M^*_1=E_k(\mathbf{0})=E_k(\mathbf{0})$ (i.e., $M^*_1$ is the encryption of the zero block under the same key $k$).

Then for $M^*=E_k(\mathbf{0})\|\mathbf{0}$:

- **CBC-MAC tag**: $\tau^*=E_k(E_k(M^*_1))=E_k(E_k(E_k(\mathbf{0})))$. This is a constant (deterministic in $k$).
- **CBC-Encrypt ciphertext** (with some $IV$): $C_1=E_k(E_k(\mathbf{0})\oplus IV)$, $C_2=E_k(C_1)$.

The CBC-MAC tag for $M^*$ does **not** depend on $IV$ (since the MAC is deterministic). But the ciphertext $C_1$ depends on $IV$.

---

## Attack 1: Breaking Integrity (INT-CTXT Forgery)

The attack exploits the fact that **the CBC-MAC of the ciphertext equals the CBC-MAC of the plaintext for messages of the form $M_1\|\mathbf{0}$**.

**Key Lemma:** For any message $M=M_1\|\mathbf{0}$, and for any random $IV$ used in CBC-Encrypt, the ciphertext is $C_1=E_k(M_1\oplus IV)$, $C_2=E_k(C_1)$. The CBC-MAC of $C$ is:
$$\text{CBC-MAC}_k(C)=E_k(C_2\oplus E_k(C_1))=E_k(E_k(C_1)\oplus E_k(C_1))=E_k(\mathbf{0}).$$

This is a **constant** — it does not depend on $M_1$ or $IV$.

Thus, for **every** message of the form $M_1\|\mathbf{0}$, regardless of $M_1$, the EtM scheme produces a ciphertext whose CBC-MAC tag is always $\tau_{\mathbf{cst}}=E_k(\mathbf{0})$.

### Forgery Construction

1. The adversary queries the encryption oracle on $M^0=\mathbf{0}\|\mathbf{0}$.
2. The oracle returns $(C^0,\tau^0)$, where $\tau^0=E_k(\mathbf{0})$ (by the lemma above).
3. The adversary chooses any **different** message $M^1=x\|\mathbf{0}$ with $x\neq\mathbf{0}$ (e.g., $x=\mathbf{1}\|\mathbf{0}$ or any non-zero $n$-bit block).
4. The adversary constructs a forgery by computing $C^1$ with a random $IV'\neq IV^0$: $C^1_1=E_k(x\oplus IV')$, $C^1_2=E_k(C^1_1)$.
5. The adversary sets $\tau^1=\tau^0=E_k(\mathbf{0})$ (the tag from step 2).
6. The adversary submits $(C^1,\tau^1)$ as a forgery.

**Why this is a valid forgery:**

- $\mathsf{Vfy}_k(C^1,\tau^1)$: The CBC-MAC of $C^1=C^1_1\|C^1_2$ is $E_k(C^1_2\oplus E_k(C^1_1))=E_k(E_k(C^1_1)\oplus E_k(C^1_1))=E_k(\mathbf{0})=\tau^1$. The tag verifies.
- The message decrypts to $M^1=x\|\mathbf{0}$ (non-trivial).
- $C^1$ was never returned by the encryption oracle (it uses $IV'$, which was never used before).
- Therefore, $C^1$ is a fresh ciphertext.

**Advantage:** The adversary forges with probability 1 after just **one** encryption query. Thus:
$$\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A})=1,$$
which is maximal (not negligible).

---

## Attack 2: Breaking Confidentiality (IND-CPA)

We now show that the same construction also leaks information, violating IND-CPA.

### Attack

The adversary chooses two challenge messages:

- $M_0=\mathbf{0}\|\mathbf{0}$
- $M_1=\mathbf{0}\|x$, where $x\in\{0,1\}^n$ is any non-zero block (e.g., $x=\mathbf{1}$ repeated $n$ times).

The adversary observes the challenge ciphertext-tag pair $(C,\tau)$.

**For $M_0=\mathbf{0}\|\mathbf{0}$:**
By the lemma above, $\tau=\mathbf{E_k(\mathbf{0})}$ and the tag always equals this constant, **for any message of the form $M_1\|\mathbf{0}$**.

**For $M_1=\mathbf{0}\|x$ with $x\neq\mathbf{0}$:**
The CBC-Encrypt produces $C_1=E_k(\mathbf{0}\oplus IV)=E_k(IV)$ and $C_2=E_k(x\oplus C_1)=E_k(x\oplus E_k(IV))$.

The CBC-MAC of $C$ is:
$$\tau=E_k(C_2\oplus E_k(C_1))=E_k(E_k(x\oplus E_k(IV))\oplus E_k(E_k(IV))).$$

This expression **does depend on $x$**. In particular, it is **not equal** to $E_k(\mathbf{0})$ with overwhelming probability. Here is why:

- $E_k(IV)$ and $E_k(IV)\oplus x$ are two distinct inputs to $E_k$ (since $x\neq\mathbf{0}$).
- By the PRP property, $E_k$ is a random permutation, so $E_k(E_k(IV))$ and $E_k(E_k(IV)\oplus x)$ are independent random values (with overwhelming probability, as $x$ ensures distinct inputs).
- Therefore $E_k(x\oplus E_k(IV))\oplus E_k(E_k(IV))$ is uniformly distributed and non-zero with overwhelming probability.
- Thus $\tau=E_k(\text{non-zero})\neq E_k(\mathbf{0})$ with overwhelming probability.

**Distinguishing strategy:**

Use a **chosen-message query** to learn the tag of a message whose ciphertext has the same structure as the challenge:

1. The adversary queries $M^{\mathsf{query}}=\mathbf{0}\|\mathbf{0}$ and receives $(C^{\mathsf{query}},\tau^{\mathsf{query}})$, where $\tau^{\mathsf{query}}$ is a tag whose CBC-MAC value equals $E_k(\mathbf{0})$ (by the lemma).
2. The adversary submits challenge messages $M_0=\mathbf{0}\|\mathbf{0}$ and $M_1=\mathbf{0}\|x$ with $x\neq\mathbf{0}$.
3. The adversary receives $(C^\star,\tau^\star)$.
4. The adversary computes the CBC-MAC tag of $C^\star$:
   - Compute $T=E_k(C^\star_1)$. Then compute $T_2=E_k(C^\star_2\oplus T)$.
5. Compare $T_2$ with $\tau^{\mathsf{query}}$:
   - If $T_2=\tau^{\mathsf{query}}$, guess $b=0$.
   - Otherwise, guess $b=1$.

**Why this works:**

- If $b=0$ (i.e., $M_b=\mathbf{0}\|\mathbf{0}$): Both $(C^{\mathsf{query}},\tau^{\mathsf{query}})$ and $(C^\star,\tau^\star)$ are encryptions of messages of the form $M_1\|\mathbf{0}$. By the lemma, both ciphertexts have CBC-MAC tags equal to $E_k(\mathbf{0})$. So $T_2=\tau^{\mathsf{query}}$ with probability 1.
- If $b=1$ (i.e., $M_b=\mathbf{0}\|x$): The tag $\tau^\star$ is the CBC-MAC of a ciphertext whose blocks involve $x\neq\mathbf{0}$. The CBC-MAC of this ciphertext is $E_k(E_k(x\oplus E_k(IV))\oplus E_k(E_k(IV)))$, which equals $E_k(\mathbf{0})$ only if $E_k(x\oplus E_k(IV))\oplus E_k(E_k(IV))=\mathbf{0}$, i.e., $E_k(x\oplus E_k(IV))=E_k(E_k(IV))$, which by the PRP property requires $x\oplus E_k(IV)=E_k(IV)$, i.e., $x=\mathbf{0}$, contradicting $x\neq\mathbf{0}$.

Thus, when $b=1$, the comparison fails with overwhelming probability.

**Advantage:** The adversary wins the IND-CPA game with overwhelming probability. Specifically:
$$\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}) \;\approx\; \tfrac{1}{2},$$
which is non-negligible.

---

## Summary of Results

| Notion | Advantage | Reason |
|--------|-----------|--------|
| INT-CTXT | $=1$ | All messages $M_1\|\mathbf{0}$ produce ciphertexts whose CBC-MAC tag is always $E_k(\mathbf{0})$; forge after 1 query. |
| IND-CPA | $\approx \tfrac{1}{2}$ | A query on $\mathbf{0}\|\mathbf{0}$ reveals $E_k(\mathbf{0})$, allowing the adversary to distinguish $\mathbf{0}\|\mathbf{0}$ from $\mathbf{0}\|x$ ($x\neq\mathbf{0}$). |

Both attacks exploit the fact that CBC-MAC of the ciphertext of a message $M_1\|\mathbf{0}$ simplifies to $E_k(\mathbf{0})$, a **constant independent of $M_1$**. This collapses the authentication tag space for an entire class of messages, making both forgery and distinguishability trivial. The root cause is that CBC-Encrypt and CBC-MAC share the same algebraic structure (chained block cipher applications), and using the same key allows an adversary to correlate the encryption and authentication components.
