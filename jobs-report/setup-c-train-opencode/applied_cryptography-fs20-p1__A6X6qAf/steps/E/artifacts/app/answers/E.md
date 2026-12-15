# Problem 1E — Security Notion for Nonce-Based MAC Schemes

## Strong Unforgeability under Nonce-Respecting Chosen-Message Attack (SUF-NMA)

The standard security notion for nonce-based MAC schemes is **strong unforgeability under nonce-respecting chosen-message attacks**, denoted SUF-NMA.

### Experiment $\text{SUF-NMA}_{\Pi, \mathcal{A}}(\lambda)$

Let $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ be a nonce-based MAC scheme. The experiment proceeds as follows:

1. $K \xleftarrow{\$} \text{KGen}(1^\lambda)$.
2. The adversary $\mathcal{A}$ is given adaptive access to a $\text{Tag}(K, n, \cdot)$ oracle. On each query $(n_i, M_i)$, the oracle returns $\tau_i \xleftarrow{\$} \text{Tag}(K, n_i, M_i)$.
3. **Nonce-respecting constraint:** $\mathcal{A}$ may not submit two queries with the same nonce $n_i = n_j$ (for $i \neq j$), even on different messages.
4. $\mathcal{A}$ outputs a forgery $(M^*, n^*, \tau^*)$.
5. $\mathcal{A}$ **wins** if all of the following hold:
   - $\text{Vfy}(K, n^*, M^*, \tau^*) = 1$ (the tag is valid), **and**
   - $n^*$ was **never used** in any tag-query $(n_i, M_i)$ made by $\mathcal{A}$, **and**
   - $(M^*, \tau^*)$ was **not** returned by the oracle.

The adversary's advantage is:

$$
\text{Adv}^{\text{SUF-NMA}}_{\Pi}(\mathcal{A}) \;=\; \Pr\Bigl[\text{SUF-NMA}_{\Pi, \mathcal{A}}(\lambda) \text{ outputs } 1\Bigr].
$$

### Security Definition

The scheme $\Pi$ is **SUF-NMA secure** if for every efficient adversary $\mathcal{A}$, the advantage $\text{Adv}^{\text{SUF-NMA}}_{\Pi}(\mathcal{A})$ is negligible in $\lambda$.

---

## Why This Notion Is Suitable

- **Nonce-respecting** captures the realistic assumption that honest parties ensure nonces are never repeated. An adversary that violates this constraint (nonce-forging) is excluded from the threat model.
- **Strong** unforgeability (as opposed to weak) requires that the adversary cannot produce a *new tag for a previously-seen* message–nonce pair — this rules out tag duplication attacks.
- **Chosen-message** model reflects the real-world scenario where an attacker can observe valid tags on messages of their choice.

A weaker notion, **weak SUF-NMA** (or EUF-NMA), would only forbid new tag–message pairs for previously queried nonces but would allow an adversary to repeat an already-seen $(M, \tau)$ pair. Strong unforgeability is the appropriate notion for most practical schemes (e.g., GMAC/CCM in GCM mode).
