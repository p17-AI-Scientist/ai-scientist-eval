# Problem 2, Question C — Generic Security of E&M

## 1. What is "Generic Security"?

In the context of authenticated encryption via generic composition, **generic security** means that the composed scheme $\mathcal{AE} = \mathsf{E\&M}(\mathcal{SE}, \mathcal{MAC})$ is AE-secure for **all possible choices** of a secure underlying encryption scheme $\mathcal{SE}$ and a secure underlying MAC scheme $\mathcal{MAC}$ — without any assumptions about the internal structure of $\mathcal{SE}$ or $\mathcal{MAC}$ beyond their respective security guarantees.

More precisely, the following statements hold:

- $\mathcal{SE}$ is IND-CPA secure (i.e., its ciphertexts are indistinguishable under chosen-plaintext attacks).
- $\mathcal{MAC}$ is EUF-CMA secure (i.e., it is existentially unforgeable under chosen-message attacks).
- The adversary $\mathcal{A}$ has only **black-box oracle access** to the encryption and MAC oracles (no knowledge of internal structure, keys, or randomness).

An AE composition is **generically AE-secure** if for **every** IND-CPA secure $\mathcal{SE}$ and **every** EUF-CMA secure $\mathcal{MAC}$, the composed scheme $\mathcal{AE}$ satisfies both IND-CPA and INT-CTXT security (or equivalently, AE-CCA security in the combined sense).

A composition achieves generic security if a **reduction** can be constructed: for any adversary $\mathcal{A}$ breaking $\mathcal{AE}$, one can build simulators $\mathcal{A}_1$ and $\mathcal{A}_2$ that break IND-CPA for $\mathcal{SE}$ and EUF-CMA for $\mathcal{MAC}$, respectively — with the reduction holding for **arbitrary** $\mathcal{SE}$ and $\mathcal{MAC}$ satisfying their respective properties.

Bellare and Namprempre (2000, *Security of Any Authenticated Encryption Scheme*) established that:

| Composition | Generically AE-Secure? |
|---|---|
| Encrypt-then-MAC (EtM) | ✅ Yes |
| MAC-then-Encrypt (MtE) | ⚠️ Only with stronger assumptions (IND-CCA2 on $\mathcal{SE}$) |
| Encrypt-and-MAC (E&M) | ❌ No |

## 2. Why E&M is Not Generically Secure

The E&M construction computes the MAC on the **plaintext** $M$, not on the ciphertext $C$. This fundamental design choice means the MAC output $\tau = \mathsf{Tag}_{k_M}(M)$ may reveal information about $M$ — information that the encryption scheme alone does not hide. While IND-CPA only requires that the ciphertext be indistinguishable, it does not prevent a **separate MAC tag** from leaking bits of the plaintext.

### 2.1 Concrete Counterexample: Breaking IND-CPA

We construct a specific IND-CPA secure encryption scheme and a specific EUF-CMA secure MAC scheme for which the E&M composition **fails IND-CPA security**.

#### The encryption scheme $\mathcal{SE}_{\mathsf{otp}}$

Let $\mathcal{SE}_{\mathsf{otp}}$ be the one-time pad:

- $\mathsf{KeyGen}$: sample $k \xleftarrow{\$} \{0,1\}^n$.
- $\mathsf{Enc}_k(M) = M \oplus k$ for $M \in \{0,1\}^n$.
- $\mathsf{Dec}_k(C) = C \oplus k$.

This scheme is **perfectly IND-CPA secure**: for any $M_0, M_1$ of equal length, $M_b \oplus k$ is uniformly distributed over $\{0,1\}^n$ (since $k$ is uniform and independent of $b$).

#### The MAC scheme $\mathcal{MAC}'$

Let $\mathcal{MAC}$ be any EUF-CMA secure MAC (e.g., HMAC-SHA256). Define $\mathcal{MAC}' = (\mathsf{KGen}, \mathsf{Tag}', \mathsf{Vfy}')$ as follows:

$$
\mathsf{Tag}'_{k}(M) = \mathsf{Tag}_{k}(M) \mathbin\Vert \mathsf{LSB}(M),
$$

where $\mathsf{LSB}(M)$ is the least significant bit of $M$, and the verification $\mathsf{Vfy}'_{k}(M, \tau \mathbin\Vert b)$ checks that $b = \mathsf{LSB}(M)$ **and** $\mathsf{Vfy}_{k}(M, \tau) = 1$.

**Claim:** $\mathcal{MAC}'$ is EUF-CMA secure.

**Proof:** Suppose there exists an adversary $\mathcal{A}'$ that forges $\mathcal{MAC}'$ with non-negligible advantage. Then $\mathcal{A}'$ outputs $(M^*, \tau^* \mathbin\Vert b^*)$ for some $M^*$ not previously queried. For this to be a valid forgery, two conditions must hold:
1. $b^* = \mathsf{LSB}(M^*)$, which $\mathcal{A}'$ can trivially compute itself (it is public knowledge).
2. $\mathsf{Vfy}_{k}(M^*, \tau^*) = 1$, which means $\mathcal{A}'$ has produced a valid tag for a new message $M^*$ under the underlying MAC.

Thus, any successful forgery against $\mathcal{MAC}'$ yields a successful forgery against the underlying EUF-CMA secure MAC $\mathcal{MAC}$ (with identical advantage). Since $\mathcal{MAC}$ is EUF-CMA secure, so is $\mathcal{MAC}'$. ∎

#### E&M Breaks IND-CPA

Now consider the E&M composition using $\mathcal{SE}_{\mathsf{otp}}$ and $\mathcal{MAC}'$:

$$
\mathsf{Enc}^{\mathsf{E\&M}}_{(k_E, k_M)}(M) = \bigl(M \oplus k_E,\; \mathsf{Tag}_{k_M}(M) \mathbin\Vert \mathsf{LSB}(M)\bigr).
$$

The adversary $\mathcal{A}$ attacks the IND-CPA security of this composed scheme as follows:

1. $\mathcal{A}$ chooses two messages $M_0, M_1 \in \{0,1\}^n$ that differ **only in their last bit** (e.g., $M_0 = 0^{n-1}0$, $M_1 = 0^{n-1}1$).
2. The oracle returns $(C, \tau \mathbin\Vert b) = (M_b \oplus k, \mathsf{Tag}_{k_M}(M_b) \mathbin\Vert \mathsf{LSB}(M_b))$.
3. From $b$, $\mathcal{A}$ learns $\mathsf{LSB}(M_b)$ directly.
4. $\mathcal{A}$ computes $\mathsf{LSB}(k) = \mathsf{LSB}(M_b) \oplus \mathsf{LSB}(C)$, since $C = M_b \oplus k$ implies $\mathsf{LSB}(k) = \mathsf{LSB}(M_b) \oplus \mathsf{LSB}(C)$.
5. Now $\mathcal{A}$ knows the last bit of the one-time pad key $k$.

At this point, if the challenge ciphertexts $M_0$ and $M_1$ differ in their last bit, then $\mathsf{LSB}(M_0) \neq \mathsf{LSB}(M_1)$. Since $\mathsf{LSB}(k)$ is known, the adversary can determine the last bit of the plaintext from **any** ciphertext $C$:

$$
\mathsf{LSB}(M_b) = \mathsf{LSB}(C) \oplus \mathsf{LSB}(k).
$$

If the IND-CPA challenge uses messages differing in the last bit, the adversary can directly distinguish which message was encrypted (by checking the last bit of the ciphertext against the known key bit), winning the game with probability 1. The advantage is:

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}_{\mathsf{E\&M}}}(\mathcal{A}) = \bigl| 1 - \tfrac{1}{2} \bigr| = \tfrac{1}{2},
$$

which is **not negligible**.

Thus, $\mathcal{AE}_{\mathsf{E\&M}}$ is **not** IND-CPA secure, even though both $\mathcal{SE}_{\mathsf{otp}}$ is IND-CPA secure and $\mathcal{MAC}'$ is EUF-CMA secure.

### 2.2 Why This Demonstration Proves Non-Generic Security

Generic security requires that the composition be secure for **every** IND-CPA secure $\mathcal{SE}$ and **every** EUF-CMA secure $\mathcal{MAC}$. Our counterexample exhibits:

- An IND-CPA secure encryption scheme $\mathcal{SE}_{\mathsf{otp}}$ (one-time pad, which is perfectly secure).
- An EUF-CMA secure MAC scheme $\mathcal{MAC}'$ (a trivial extension of a secure MAC).
- Yet the E&M composition fails IND-CPA security (with advantage $1/2$).

Since there exist IND-CPA and EUF-CMA secure schemes for which E&M is not AE-secure, E&M is **not generically secure**.

### 2.3 Root Cause: The MAC Does Not Protect the Ciphertext

The fundamental issue is architectural: in E&M, the MAC is computed on the **plaintext** $M$ rather than the **ciphertext** $C$. This has two consequences:

1. **Information leakage (IND-CPA failure):** The tag $\tau$ is a function of $M$, and its output may reveal bits of $M$ that the encryption scheme is supposed to hide. IND-CPA security of $\mathcal{SE}$ alone does not prevent this, because IND-CPA only constrains what the ciphertext reveals — it says nothing about the MAC tag.

2. **No ciphertext integrity (INT-CTXT failure):** Since the MAC does not cover the ciphertext, it does not prevent an adversary from producing a modified (malleable) ciphertext that decrypts to a valid — but unintended — plaintext. While a direct INT-CTXT forgery is harder to construct than the IND-CPA attack above (the MAC must still verify on the *new* plaintext), the lack of ciphertext binding means that no general reduction from AE-security to IND-CPA + EUF-CMA can be built.

## 3. Summary

E&M is not generically secure because it decouples the MAC computation from the ciphertext. The tag $\mathsf{Tag}_k(M)$ is a separate oracle output that operates on the plaintext, creating an information channel through which the encryption scheme's confidentiality guarantees can be bypassed. In contrast, EtM (encrypt-then-MAC) achieves generic security because the MAC is computed on the ciphertext, binding authentication to the encrypted representation and preventing any such leakage.
