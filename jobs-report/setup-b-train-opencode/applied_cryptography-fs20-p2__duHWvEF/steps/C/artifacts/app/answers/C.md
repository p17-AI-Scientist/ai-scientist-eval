# Problem 2C: E&M Is Not Generically Secure

## 1. What "Generic Security" Means

In this context, *generic security* (or *generic composability*) of an AE construction means that the construction is secure **for all** instantiations of its underlying building blocks, provided each building block satisfies its own security definition.

Formally, let $\mathcal{C}$ be a composition method (such as E&M, EtM, or MtE) that takes as input an encryption scheme $\Pi_E$ and a MAC scheme $\Pi_M$. We say that $\mathcal{C}$ is **generically secure** if the following holds:

> For **every** encryption scheme $\Pi_E$ that is IND-CPA secure and **every** MAC scheme $\Pi_M$ that is SUF-CMA (strongly unforgeable under chosen-message attacks) secure, the composed scheme $\mathcal{C}(\Pi_E, \Pi_M)$ is an AE-secure scheme (i.e., it satisfies both IND-CPA and INT-CTXT).

Equivalently, generic security asserts that the security of the composition follows from the security of the components **without any assumptions about their internal structure** — it holds uniformly across all valid instantiations.

The contrapositive is the key: to show that a composition is **not** generically secure, it suffices to construct specific IND-CPA secure $\Pi_E^*$ and SUF-CMA secure $\Pi_M^*$ such that $\mathcal{C}(\Pi_E^*, \Pi_M^*)$ is **not** AE-secure. This is a counterexample in the space of cryptoschemes.

---

## 2. Why E&M Is Not Generically Secure: A Counterexample

We will construct specific encryption and MAC schemes that are individually secure but whose E&M composition is **not** IND-CPA secure. This proves that E&M is not generically secure.

### 2.1 The Building Blocks

Let $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}_E, \mathsf{Dec}_E)$ be **any** IND-CPA secure symmetric encryption scheme.

Let $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}_M, \mathsf{Vfy}_M)$ be **any** SUF-CMA secure MAC scheme.

Both are assumed to exist (e.g., any standard secure construction). We will modify them slightly to create our counterexample.

### 2.2 Construction of $\Pi_E^*$ and $\Pi_M^*$

Define the modified encryption scheme $\Pi_E^* = (\mathsf{KGen}_E^*, \mathsf{Enc}_E^*, \mathsf{Dec}_E^*)$:

- $\mathsf{KGen}_E^* = \mathsf{KGen}_E$.
- $\mathsf{Enc}_E^*(n, m) = \mathsf{Enc}_E(n, m)$ — identical to the original, unchanged.
- $\mathsf{Dec}_E^* = \mathsf{Dec}_E$.

Clearly $\Pi_E^*$ is IND-CPA secure: it is exactly the same scheme as $\Pi_E$.

Define the modified MAC scheme $\Pi_M^* = (\mathsf{KGen}_M^*, \mathsf{Tag}_M^*, \mathsf{Vfy}_M^*)$:

- $\mathsf{KGen}_M^* = \mathsf{KGen}_M$.
- $\mathsf{Tag}_M^*(m) = \bigl(\mathsf{Tag}_M(m) \,\|\, m_0\bigr)$,

  where $m_0$ denotes the **first bit** of the message $m$ (we assume messages are bit strings of length at least 1).

- $\mathsf{Vfy}_M^*(m, (\tau, b)) = \mathsf{Vfy}_M(m, \tau) \;\wedge\; (m_0 = b)$.

**Claim: $\Pi_M^*$ is SUF-CMA secure.**

*Proof.* Suppose there exists an adversary $\mathcal{A}^*$ that forges $\Pi_M^*$ with non-negligible probability. On input $k_M$, $\mathcal{A}^*$ may query a tagging oracle $\mathsf{Tag}_M^*(m)$ and returns a forgery $(m^*, (\tau^*, b^*))$. For this to be a valid forgery:

1. $(m^*, \tau^*, b^*)$ was not output by the tagging oracle on any previous query, and
2. $\mathsf{Vfy}_M^*(m^*, (\tau^*, b^*)) = \top$, meaning $\mathsf{Vfy}_M(m^*, \tau^*) = \top$ and $(m^*)_0 = b^*$.

Construct a forgery adversary $\mathcal{A}$ against $\Pi_M$: on input $k_M$, $\mathcal{A}$ plays the SUF-CMA game for $\Pi_M$ and runs $\mathcal{A}^*$. Whenever $\mathcal{A}^*$ queries $m$, $\mathcal{A}$ forwards $m$ to its own tagging oracle and returns the full output $(\mathsf{Tag}_M(m), m_0)$ to $\mathcal{A}^*$. When $\mathcal{A}^*$ outputs $(m^*, (\tau^*, b^*))$, $\mathcal{A}$ outputs $(m^*, \tau^*)$ as its own forgery.

Since $\mathsf{Vfy}_M^*(m^*, (\tau^*, b^*)) = \top$ implies $\mathsf{Vfy}_M(m^*, \tau^*) = \top$, the pair $(m^*, \tau^*)$ is a valid MAC forgery for $\Pi_M$. Moreover, $(m^*, (\tau^*, b^*))$ was not returned by the $\mathsf{Tag}_M^*$ oracle, which means either $(m^*, \tau^*)$ was not returned by the $\mathsf{Tag}_M$ oracle, or $(m^, b^*)$ includes a different bit. In any case, $(m^*, \tau^*)$ constitutes a valid forgery for $\Pi_M$ unless $m^*$ was exactly queried and the exact same tag was returned — but then $(m^*, (\tau^*, b^*))$ would have been output by the oracle, contradicting the forgery.

Thus $\mathcal{A}$ forges $\Pi_M$ with the same probability as $\mathcal{A}^*$ forges $\Pi_M^*$, which must be negligible. Therefore $\Pi_M^*$ is SUF-CMA secure.

### 2.3 The E&M Composition Is Not IND-CPA Secure

Consider the E&M composition of $\Pi_E^*$ and $\Pi_M^*$. The encryption algorithm is:

$$\mathsf{Enc}_{E\&M}(n, m) \;=\; \bigl(\; \mathsf{Enc}_E^*(n, m) \;,\; \mathsf{Tag}_M^*(m) \;\bigr) \;=\; \bigl(\; \mathsf{Enc}_E(n, m) \;,\; \mathsf{Tag}_M(m) \,\|\, m_0 \;\bigr).$$

The tag $\tau = \mathsf{Tag}_M(m) \,\|\, m_0$ **leaks the first bit** of the plaintext $m$.

We now construct an IND-CPA adversary $\mathcal{A}$ against this E&M AE scheme:

1. $\mathcal{A}$ chooses two challenge messages of equal length that differ **only in the first bit**:
   $$m_0 = 0 \,\|\, x, \qquad m_1 = 1 \,\|\, x,$$
   where $x$ is any fixed bit string of appropriate length.

2. $\mathcal{A}$ submits $(m_0, m_1)$ to the IND-CPA challenge oracle and receives
   $$(c, \tau) \;=\; \bigl(\mathsf{Enc}_E(n, m_b), \; \mathsf{Tag}_M(m_b) \,\|\, (m_b)_0 \bigr).$$

3. $\mathcal{A}$ parses $\tau = (\tau', b)$, where $b \in \{0, 1\}$ is the last bit of the tag.

4. $\mathcal{A}$ outputs $b$ as its guess for $b$ (i.e., if $b = 0$ guess $0$, if $b = 1$ guess $1$).

Since $(m_b)_0$ is exactly the bit $b$ chosen by the challenger, and $m_0$ and $m_1$ have first bits 0 and 1 respectively, the bit $b$ extracted from the tag equals the challenge bit with probability 1. Therefore:

$$\Pr[\mathcal{A} \text{ wins}] = 1, \qquad \mathsf{Adv}^{\text{ind-cpa}}_{E\&M}(\mathcal{A}) = 1.$$

The advantage is maximal (equal to 1), which is **far from negligible**. Hence, the E&M composition is **not** IND-CPA secure.

### 2.4 Conclusion

We have exhibited:

- An encryption scheme $\Pi_E^*$ that is IND-CPA secure.
- A MAC scheme $\Pi_M^*$ that is SUF-CMA secure.
- A concrete adversary $\mathcal{A}$ that breaks IND-CPA of the E&M composition with advantage 1.

Therefore, E&M is **not generically secure**: the security of the composition does not follow from the security of the components alone. The problem is that the MAC, in E&M, is computed over the plaintext, and a suitably designed MAC can leak information about the plaintext (e.g., one bit), thereby compromising the confidentiality of the encryption.

---

## 3. Why EtM Avoids This Problem

For comparison, note that EtM does not suffer from this issue. In EtM, the MAC is computed over the **ciphertext** $c$, not the plaintext $m$. Since $\mathsf{Tag}(c)$ depends only on the ciphertext and not on any bits of $m$ that are not already hidden inside $c$, and since $c$ is IND-CPA secure (reveling no bits of $m$), the MAC tag cannot leak information about $m$ beyond what is already leaked by $c$. Thus EtM achieves generic security (Bellare–Namprempre theorem).

---

*End of Answer.*
