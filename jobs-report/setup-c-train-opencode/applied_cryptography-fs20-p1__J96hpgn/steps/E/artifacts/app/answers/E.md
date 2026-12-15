# Problem 1 – Question E

## Security notion for a nonce‑based MAC

We adopt **strong unforgeability under a nonce‑based chosen‑message attack (SUF‑NC‑CMA)**.  The experiment is defined for a security parameter \(\lambda\) and a probabilistic polynomial‑time adversary \(\mathcal{A}\).

1. **Setup**
   - Generate a secret key \(K \gets \text{KGen}(1^{\lambda})\).
   - Give \(\mathcal{A}\) access to a **Tag oracle** \(\mathcal{O}_{\text{Tag}}\) that on input a **fresh nonce** \(N \in \mathcal{N}\) and a message \(M \in \mathcal{X}\) returns the tag \(T = \text{Tag}_K(N,M)\).  *Fresh* means the oracle refuses any query that repeats a nonce already used with the same key.

2. **Query phase**
   - \(\mathcal{A}\) may adaptively query \(\mathcal{O}_{\text{Tag}}\) on any number of fresh \((N_i,M_i)\) pairs, receiving tags \(T_i\).

3. **Forgery output**
   - After the query phase, \(\mathcal{A}\) outputs a triple \((N^*,M^*,T^*)\).

4. **Winning condition**
   \(\mathcal{A}\) wins if **both** conditions hold:
   - **Validity**: \(\text{Vfy}_K(N^*,M^*,T^*) = \text{accept}\).
   - **Novelty**: either
     1. \((N^*,M^*)\) was never queried to the Tag oracle (a new nonce‑message pair), **or**
     2. \((N^*,M^*)\) was queried, but \(T^* \neq \text{Tag}_K(N^*,M^*)\) (a new tag for a previously‑tagged pair).

The **advantage** of \(\mathcal{A}\) is
\[\text{Adv}^{\text{SUF‑NC‑CMA}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A}\text{ wins the experiment}].\]

A nonce‑based MAC \(\Pi\) is **secure** if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\text{negl}(\lambda)\) such that
\[\text{Adv}^{\text{SUF‑NC‑CMA}}_{\Pi}(\mathcal{A}) \le \text{negl}(\lambda).\]

This notion captures the requirement that, even after seeing arbitrarily many valid tags for fresh nonces, an adversary cannot forge a new valid tag either on a fresh nonce‑message pair or by altering the tag on a previously‑used pair.