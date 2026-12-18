# Problem 1E — Security Notion for Nonce-Based MAC Schemes

## Security Notion: SUF-NMA (Strong Unforgeability under Nonce-Misuse-Resistant? No — Strong Unforgeability under Nonce-Based Chosen-Message Attack)

The standard security notion is **SUF-NMA** (Strong Unforgeability under Nonce-based **M**ulti-user **A**ttack? No — the standard terminology is **SUF-CMA** adapted to the nonce-based setting, often called **SUF-NMA**: *Strong Unforgeability under **N**once-**M**ulti-**A**ttack*, though the most common name is simply **SUF-CMA for nonce-based MACs**, denoted **SUF-nCMA** or **nSUF-CMA**).

The most widely used notation is **SUF-NMA** (Strong Unforgeability under **N**on-**M**ulti **A**ttack — i.e., single-user). Below I define it precisely.

---

## The Experiment $\textsf{SUF-NMA}\text{-}\textsf{Exp}_{\Pi,A}(1^\lambda)$

Let $\Pi = (\textsf{KGen}, \textsf{Tag}, \textsf{Vfy})$ be a nonce-based MAC scheme and $A$ a probabilistic polynomial-time adversary.

1. **Setup:** The challenger computes $K \xleftarrow{\$} \textsf{KGen}(1^\lambda)$.

2. **Tagging Oracle:** $A$ can query a tagging oracle $\textsf{Tag}(\cdot, \cdot)$. On input $(n, M)$, the challenger checks that $n$ has not been used before. If $n$ is new, the challenger computes $T \xleftarrow{\$} \textsf{Tag}(K, n, M)$, records the pair $(n, M, T)$, and returns $T$. If $n$ has been used previously, the challenger returns $\bot$ (or simply rejects — nonce repetition is disallowed).

3. **Output:** $A$ outputs a candidate forgery tuple $(n^*, M^*, T^*)$.

4. **Winning Condition:** $A$ wins if:
   - (a) $\textsf{Vfy}(K, n^*, M^*, T^*) = 1$ (the tag verifies), and
   - (b) $(n^*, M^*, T^*) \neq (n_i, M_i, T_i)$ for all queries $i$ made by $A$.

   Condition (b) is the **strong unforgeability** condition: the forgery must be a fresh (nonce, message, tag) triple. Note that even if $(n^*, M^*)$ equals a previously queried pair, $A$ can only win if $T^* \neq T_i$ (i.e., a different valid tag for the same nonce-message pair).

---

## Security Advantage

The advantage of adversary $A$ against the nonce-based MAC scheme $\Pi$ is defined as:

$$
\mathbf{Adv}_{\Pi, A}^{\mathsf{suf-nma}} = \Pr\Bigl[ K \xleftarrow{\$} \textsf{KGen}();\ (n^*, M^*, T^*) \leftarrow A^{\textsf{Tag}(\cdot, \cdot)};\ \textsf{Vfy}(K, n^*, M^*, T^*) = 1 \ \wedge\ \forall i,\ (n_i^*, M_i^*, T_i^*) \neq (n_i, M_i, T_i) \Bigr].
$$

The scheme $\Pi$ is said to be **secure** if for all PPT adversaries $A$, $\mathbf{Adv}_{\Pi, A}^{\mathsf{suf-nma}}$ is negligible in the security parameter $\lambda$.

---

## Remarks

- **Why SUF and not EUF?** Strong unforgeability is the natural notion for MACs (following Bellare, Canetti, Krawczyk). It ensures that even re-submitting a previously seen (nonce, message) pair with a different tag is infeasible. For many nonce-based schemes (e.g., counter-based MACs), the tag for a given (nonce, message) pair is deterministic, making EUF and SUF coincide. But the SUF definition is strictly stronger and thus more appropriate as a baseline security notion.

- **Nonce uniqueness enforced by the oracle:** The security game enforces nonce uniqueness by having the oracle reject repeated nonces. This means the adversary cannot learn about the effects of nonce misuse; it can only observe each (nonce, message) pair exactly once.

- **Single-user setting:** The definition above is for the single-user case (**nSUF-CMA**). In the multi-user setting, the challenger generates $u$ keys, and the adversary has access to tagging oracles for all $u$ users. The advantage in the multi-user case is generally bounded by $u$ times the single-user advantage.

- **Alternative: NMMA (Nonce-Misuse-Resistant MAC):** A stronger notion, **NMMA** (Bellare and Ristenblatt), allows the adversary to request tags with repeated nonces under the same key. In that model, the adversary must still produce a forgery that was never returned by the oracle. NMMA provides security even when nonces are repeated, but this is a strictly stronger requirement and not the standard baseline notion for nonce-based MACs.
