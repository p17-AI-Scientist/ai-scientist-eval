# Problem 2, Question D — Sketch Proof of Generic Security for Encrypt-then-MAC (EtM)

## Security Assumptions

The EtM construction is proven generically secure under two assumptions about the component schemes $\Sigma_E$ and $\Sigma_M$:

1. **The encryption scheme $\Sigma_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ is IND-CPA secure.**

   That is, for every probabilistic polynomial-time (PPT) adversary $\mathcal{B}$, the advantage $\mathbf{Adv}^{\text{IND-CPA}}_{\Sigma_E}(\mathcal{B})$ is a negligible function of the security parameter.

2. **The MAC scheme $\Sigma_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ is EUF-CMA secure** (existentially unforgeable under chosen-message attacks).

   That is, for every PPT adversary $\mathcal{C}$, the advantage $\mathbf{Adv}^{\text{EUF-CMA}}_{\Sigma_M}(\mathcal{C})$ is a negligible function of the security parameter.

> **Remark on MAC assumptions.** For deterministic MACs (e.g., HMAC), EUF-CMA alone suffices. For probabilistic MACs, one additionally assumes that producing two distinct valid tags for the *same* message is infeasible (sometimes called "strong" EUF-CMA). In what follows we assume the MAC is deterministic, so that each ciphertext has a unique valid tag.

---

## Theorem (Bellare–Namprempre, 2000)

> Let $\Sigma_E$ be an IND-CPA secure encryption scheme and $\Sigma_M$ be an EUF-CMA secure MAC scheme. Then the Encrypt-then-MAC (EtM) construction is generically AE-secure, i.e., it is both IND-CPA secure and INT-CTXT secure.

The proof is a *generic* reduction: the security of the composed scheme follows from the security of the components via black-box reductions that interact with $\Sigma_E$ and $\Sigma_M$ only through their public interfaces (encryption/oracle queries and tag verification). No properties of the internal implementations are used.

---

## Proof Sketch

The EtM scheme $\mathcal{AE}_{\text{EtM}}$ is defined as follows:

- **$\mathsf{KGen}(1^\lambda)$**: Sample $k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda)$ and $k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda)$; output $k = (k_E, k_M)$.
- **$\mathsf{Enc}_{(k_E,k_M)}(m)$**: Compute $c \leftarrow \mathsf{Enc}_{k_E}(m)$ and $t \leftarrow \mathsf{Tag}_{k_M}(c)$; output $\tau = (c, t)$.
- **$\mathsf{Dec}_{(k_E,k_M)}(c, t)$**: If $\mathsf{Vfy}_{k_M}(c, t) = 0$, output $\perp$. Otherwise, output $\mathsf{Dec}_{k_E}(c)$.

We prove IND-CPA and INT-CTXT security of EtM separately.

---

### Claim 1: EtM is IND-CPA Secure

**Reduction.** Let $\mathcal{A}$ be a PPT adversary that breaks the IND-CPA security of $\mathcal{AE}_{\text{EtM}}$ with non-negligible advantage $\varepsilon$. We construct an adversary $\mathcal{B}$ against the IND-CPA security of $\Sigma_E$.

Adversary $\mathcal{B}$ interacts with the IND-CPA challenger for $\Sigma_E$ as follows:

1. **Key generation.** $\mathcal{B}$ samples $k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda)$ on its own and starts running $\mathcal{A}$.
2. **Encryption queries.** When $\mathcal{A}$ makes an encryption query $m^{(i)}$, $\mathcal{B}$ queries its IND-CPA encryption oracle to obtain $c^{(i)} = \mathsf{Enc}_{k_E}(m^{(i)})$, computes $t^{(i)} = \mathsf{Tag}_{k_M}(c^{(i)})$, and returns $(c^{(i)}, t^{(i)})$ to $\mathcal{A}$.
3. **Challenge phase.** When $\mathcal{A}$ outputs two messages $(m_0, m_1)$, $\mathcal{B}$ forwards them to its IND-CPA challenger. The challenger samples $b \xleftarrow{\$} \{0, 1\}$ and returns $c^* = \mathsf{Enc}_{k_E}(m_b)$. $\mathcal{B}$ computes $t^* = \mathsf{Tag}_{k_M}(c^*)$ and sends the challenge $\tau^* = (c^*, t^*)$ to $\mathcal{A}$.
4. **Guess.** $\mathcal{A}$ outputs a bit $b'$. $\mathcal{B}$ outputs $b'$ as its own guess.

**Correctness of the simulation.** In this simulation, $\mathcal{A}$'s view is distributed *exactly* as in the real EtM IND-CPA game:

- The encryption oracle returns real ciphertext/tag pairs $(\mathsf{Enc}_{k_E}(m^{(i)}), \mathsf{Tag}_{k_M}(\mathsf{Enc}_{k_E}(m^{(i)})))$, which is precisely how EtM encryption works.
- The challenge is $(\mathsf{Enc}_{k_E}(m_b), \mathsf{Tag}_{k_M}(\mathsf{Enc}_{k_E}(m_b)))$, which is exactly the EtM challenge for message $m_b$.

Since the simulation is perfect, $\mathcal{A}$'s success probability is unchanged:

$$\Pr[\mathcal{B} \text{ wins}] = \Pr[\mathcal{A} \text{ wins}] = \tfrac{1}{2} + \varepsilon.$$

Thus, $\mathcal{B}$'s advantage is:

$$\mathbf{Adv}^{\text{IND-CPA}}_{\Sigma_E}(\mathcal{B}) = \left|\Pr[\mathcal{B} \text{ wins}] - \tfrac{1}{2}\right| = \varepsilon = \mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}).$$

Since $\Sigma_E$ is IND-CPA secure, $\mathbf{Adv}^{\text{IND-CPA}}_{\Sigma_E}(\mathcal{B})$ is negligible, and therefore $\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A})$ is negligible.

> **Key insight.** The reduction is straightforward because EtM verifies the MAC *before* decryption, so the adversary never receives decryption results for tampered ciphertexts. The only information the adversary obtains about the plaintext is through the ciphertext (which is IND-CPA secure) and the tag (which is a deterministic function of the ciphertext). The reduction needs only its IND-CPA encryption oracle for the encryption component and generates the MAC key itself.

---

### Claim 2: EtM is INT-CTXT Secure

**Reduction.** Let $\mathcal{A}$ be a PPT adversary that forges the INT-CTXT game for $\mathcal{AE}_{\text{EtM}}$ with non-negligible advantage $\delta$. We construct an adversary $\mathcal{C}$ against the EUF-CMA security of $\Sigma_M$.

Adversary $\mathcal{C}$ interacts with the EUF-CMA challenger for $\Sigma_M$ as follows:

1. **Key generation.** $\mathcal{C}$ samples $k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda)$ on its own and starts running $\mathcal{A}$.
2. **Encryption queries.** When $\mathcal{A}$ makes an encryption query $m^{(i)}$, $\mathcal{C}$ computes $c^{(i)} = \mathsf{Enc}_{k_E}(m^{(i)})$, queries the EUF-CMA tagging oracle to obtain $t^{(i)} = \mathsf{Tag}_{k_M}(c^{(i)})$, and returns $(c^{(i)}, t^{(i)})$ to $\mathcal{A}$.
3. **Forgery.** When $\mathcal{A}$ outputs a candidate forgery $\tau^* = (c^*, t^*)$, $\mathcal{C}$ outputs $(c^*, t^*)$ as its own forgery for the EUF-CMA game.

**Correctness of the reduction.** We verify that $\mathcal{C}$ wins the EUF-CMA game whenever $\mathcal{A}$ wins the INT-CTXT game:

- If $\mathcal{A}$ wins, then $\mathsf{Dec}_{(k_E,k_M)}(c^*, t^*) \neq \perp$, which means $\mathsf{Vfy}_{k_M}(c^*, t^*) = 1$ (the tag is valid).
- If $\mathcal{A}$ wins, then $\tau^* = (c^*, t^*) \notin \mathcal{S}$, where $\mathcal{S}$ is the set of previously returned ciphertext/tag pairs. Since the MAC is deterministic, each ciphertext $c^{(i)}$ has a unique valid tag $t^{(i)} = \mathsf{Tag}_{k_M}(c^{(i)})$. Therefore:
  - If $c^* = c^{(i)}$ for some $i$, then the only valid tag for $c^*$ is $t^{(i)}$, so we must have $t^* = t^{(i)}$, meaning $\tau^* = (c^{(i)}, t^{(i)}) \in \mathcal{S}$, contradicting that $\mathcal{A}$ wins.
  - Hence, $c^*$ is a *new* ciphertext: $c^* \notin \{c^{(1)}, c^{(2)}, \ldots\}$.
- Since $c^*$ was never encrypted by the scheme, it was never queried to the MAC tagging oracle. Thus, $(c^*, t^*)$ is a valid EUF-CMA forgery for $\Sigma_M$.

It follows that:

$$\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \leq \mathbf{Adv}^{\text{EUF-CMA}}_{\Sigma_M}(\mathcal{C}).$$

Since $\Sigma_M$ is EUF-CMA secure, $\mathbf{Adv}^{\text{EUF-CMA}}_{\Sigma_M}(\mathcal{C})$ is negligible, and therefore $\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A})$ is negligible.

> **Key insight.** The MAC authenticates the ciphertext *before* decryption takes place. Any forgery by $\mathcal{A}$ must include a valid MAC tag for a ciphertext that was never authenticated — which is exactly a MAC forgery. This is why EtM is INT-CTXT secure: the MAC's unforgeability directly translates to ciphertext integrity. The "verify first, decrypt later" order is essential: it ensures the decryption oracle never processes malformed ciphertexts.

---

## Security Bound

Combining both claims, for any PPT adversary $\mathcal{A}$ against the AE security of the EtM scheme:

$$\mathbf{Adv}^{\text{AE}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \;\leq\; \mathbf{Adv}^{\text{IND-CPA}}_{\Sigma_E}(\mathcal{B}) \;+\; \mathbf{Adv}^{\text{EUF-CMA}}_{\Sigma_M}(\mathcal{C}),$$

where $\mathcal{B}$ and $\mathcal{C}$ are the reductions constructed above. The coefficients in this bound are all $1$, and the running times of $\mathcal{B}$ and $\mathcal{C}$ are essentially the same as that of $\mathcal{A}$ (plus the cost of the internal key generation and tag computations, which is polynomial). This confirms that the security loss in the reduction is tight.

---

## Why the Proof is "Generic"

The reductions $\mathcal{B}$ and $\mathcal{C}$ are *black-box*: they interact with $\Sigma_E$ and $\Sigma_M$ only through their public interfaces:

- $\mathcal{B}$ uses $\Sigma_E$ only as an encryption oracle (IND-CPA queries), and $\Sigma_M$ only by sampling a key and computing tags — it never calls the verification or key-generation routines of $\Sigma_M$ on its behalf.
- $\mathcal{C}$ uses $\Sigma_E$ only by sampling a key and computing encryptions internally, and $\Sigma_M$ only as a tagging oracle (EUF-CMA queries).

No structural properties of $\Sigma_E$ or $\Sigma_M$ are exploited. The proof works for *any* instantiation of $\Sigma_E$ (that is IND-CPA secure) and *any* instantiation of $\Sigma_M$ (that is EUF-CMA secure). This universality is what makes EtM **generically secure**.

By contrast, Question C showed that E&M is *not* generically secure: a single counterexample (an IND-CPA encryption composed with a MAC that leaks one bit in its tag) breaks the IND-CPA security of the composition. EtM avoids this vulnerability because the MAC authenticates the ciphertext (not the plaintext), and the ciphertext hides the plaintext by the IND-CPA assumption.

---

## Summary

| Component | Assumption | Used in |
|---|---|---|
| $\Sigma_E$ | IND-CPA secure | Claim 1: reduces EtM-IND-CPA to $\Sigma_E$-IND-CPA |
| $\Sigma_M$ | EUF-CMA secure | Claim 2: reduces EtM-INT-CTXT to $\Sigma_M$-EUF-CMA |

The EtM construction is generically secure as an AE scheme because:

1. **Confidentiality (IND-CPA)** follows from the IND-CPA security of the underlying encryption: the MAC tag, being a function of the ciphertext, does not leak additional information about the plaintext beyond what the ciphertext already reveals.

2. **Integrity (INT-CTXT)** follows from the EUF-CMA security of the underlying MAC: any valid forgery requires a valid MAC tag for a never-before-authenticated ciphertext, which is a MAC forgery.

This is the fundamental result of Bellare and Namprempre (2000) on generic composition of encryption and MAC for authenticated encryption.
