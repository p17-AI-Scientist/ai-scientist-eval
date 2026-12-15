# Problem 1F — Why Carter-Wegman MAC is Secure

## Construction Recap

Let $F : \mathcal{K}_1 \times \mathcal{N} \to \mathcal{T}$ be a PRF, and let $H : \mathcal{K}_2 \times \mathcal{M} \to \mathcal{T}$ be an $\epsilon$-DUHF on the additive group $(\mathcal{T}, +)$. The Carter-Wegman MAC with nonce $N \in \mathcal{N}$ and message $M \in \mathcal{M}$ computes:

$$\text{Tag}(K_1, K_2, N, M) \;=\; F(K_1, N) \;+\; H(K_2, M),$$

where $K_1 \xleftarrow{\$} \mathcal{K}_1$ and $K_2 \xleftarrow{\$} \mathcal{K}_2$ are independent keys.

The verification algorithm is: $\text{Vfy}(K_1, K_2, N, M, \tau) = 1$ iff $\tau = F(K_1, N) + H(K_2, M)$.

---

## Security Argument (Two-Case Analysis)

Consider a nonce-based MAC adversary $\mathcal{A}$ that outputs a forgery $(N^*, M^*, \tau^*)$. We distinguish two mutually exclusive cases based on the history of tag-oracle queries.

### Case (i): $N^*$ Was Never Used Before

The adversary's tag queries were of the form $(N_i, M_i)$ for $i = 1, \dots, q$, with all $N_i$ distinct (nonce-respecting). By assumption, $N^* \notin \{N_1, \dots, N_q\}$.

For each such query, the oracle returned:

$$\tau_i \;=\; F(K_1, N_i) \;+\; H(K_2, M_i).$$

The forgary succeeds if:

$$\tau^* \;=\; F(K_1, N^*) \;+\; H(K_2, M^*).\tag{1}$$

**Why this is hard:** The term $F(K_1, N^*)$ was never queried, so from the adversary's perspective it is pseudorandom (by PRF security). More precisely, the value $F(K_1, N^*)$ is uniformly distributed in $\mathcal{T}$ and is statistically independent of all of $\mathcal{A}$'s observations $\{\tau_i\}_{i=1}^q$, $\{N_i\}_{i=1}^q$, and $\{M_i\}_{i=1}^q$. This is because:

- Under a truly random function $R$ replacing $F$, the value $R(N^*)$ is uniformly random and independent of $R(N_1), \dots, R(N_q)$ (since $N^*$ is distinct from all queried nonces).
- By PRF security, the real and random worlds are computationally indistinguishable.

Therefore, $\mathcal{A}$ must "guess" the unknown value $F(K_1, N^*) + H(K_2, M^*)$ where $H(K_2, M^*)$ is fixed once $M^*$ is chosen but $F(K_1, N^*)$ is uniformly random in $\mathcal{T}$. The probability of guessing correctly is at most:

$$\Pr[\text{case (i) succeeds}] \;\leq\; \frac{1}{|\mathcal{T}|}.$$

This term is negligible for any reasonable tag space (e.g., $|\mathcal{T}| = 2^{128}$).

### Case (ii): $N^*$ Was Previously Used (Nonce Reuse)

By assumption, $N^* = N_j$ for some $j \in \{1, \dots, q\}$. The adversary previously received:

$$\tau_j \;=\; F(K_1, N_j) \;+\; H(K_2, M_j),$$

and wants to produce $\tau^*$ such that:

$$\tau^* \;=\; F(K_1, N^*) \;+\; H(K_2, M^*) \;=\; F(K_1, N_j) \;+\; H(K_2, M^*).\tag{2}$$

**How the adversary can exploit the known tag:** The adversary knows $\tau_j$, so it can compute:

$$\tau_j \;-\; H(K_2, M_j) \;=\; F(K_1, N_j) \tag{3}$$

**in the group $\mathcal{T}$.** However, the adversary does *not* know $H(K_2, M_j)$, because $H$ is keyed with the secret key $K_2$. Therefore, $F(K_1, N_j)$ itself remains hidden.

To forge, the adversary needs:

$$\tau^* \;=\; F(K_1, N_j) \;+\; H(K_2, M^*).$$

Substituting from (3), the only valid tag is:

$$\tau^*_{\text{valid}} \;=\; \bigl(\tau_j - H(K_2, M_j)\bigr) \;+\; H(K_2, M^*) \;=\; \tau_j \;+\; \Bigl[H(K_2, M^*) \;-\; H(K_2, M_j)\Bigr].$$

Let $\delta = H(K_2, M^*) - H(K_2, M_j)$. The valid tag is $\tau^*_{\text{valid}} = \tau_j + \delta$, where $\delta$ depends on the secret key $K_2$.

**Why this is hard (DUHF property):** The adversary may try to output $\tau^* = \tau_j + \delta'$ for some $\delta'$ it chooses. The forgery is valid only if $\delta' = \delta = H(K_2, M^*) - H(K_2, M_j)$. By the definition of the $\epsilon$-DUHF:

$$\Pr_{K_2}\Bigl[H(K_2, M^*) - H(K_2, M_j) = \delta'\Bigr] \;\leq\; \epsilon,$$

for any fixed $\delta'$ (and even for any $\delta'$ that may depend on public information but not on $K_2$). Thus:

$$\Pr[\text{case (ii) succeeds}] \;\leq\; \epsilon.$$

The forgery probability is bounded by the DUHF's indistinguishability parameter $\epsilon$, which should be negligible (e.g., $\epsilon = 2^{-128}$).

---

## Summary

The overall advantage of any adversary is bounded by:

$$\text{Adv}^{\text{SUF-NMA}}_{\text{CW}}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{PRF}}_{F}(\mathcal{B}) \;+\; \epsilon \;+\; \frac{1}{|\mathcal{T}|}.$$

- **Case (i)** (new nonce): the PRF provides perfect secrecy of the MAC tag, since $F(K_1, N^*)$ acts as a one-time pad over $\mathcal{T}$ and is unknown to the adversary.
- **Case (ii)** (nonce reuse): the DUHF property guarantees that the difference $H(K_2, M^*) - H(K_2, M_j)$ is unpredictable, so the adversary cannot compute the correct tag correction to apply to a previously seen tag.

This two-case analysis shows why the Carter-Wegman construction achieves strong unforgeability: the PRF protects fresh nonces, and the DUHF protects against nonce-reuse forgeries. Both components must be secure for the overall scheme to be secure.
