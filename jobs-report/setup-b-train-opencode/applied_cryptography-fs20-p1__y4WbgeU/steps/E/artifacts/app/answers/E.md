# Problem 1E — Security Notion for Nonce-Based MAC Schemes

## Security Game: NB-SUF-CMA

The standard security notion for nonce-based MACs is **nonce-based strong unforgeability under chosen-message attacks** (NB-SUF-CMA). It is defined via the following game between a challenger and a PPT adversary $A$:

### Setup

1. The challenger runs $K \leftarrow \text{KGen}(1^\lambda)$.

### Query Phase

2. $A$ submits a sequence of adaptive queries $(N_i, M_i)$ for $i = 1, 2, \dots, q$, where $N_i \in \mathcal{N}$ is the nonce and $M_i \in \mathcal{M}$ is the message.
3. **Nonce-repetition constraint:** the challenger rejects (or the game aborts) if any submitted nonce $N_i$ equals a previously used nonce $N_j$ for $j < i$. In other words, all queried nonces must be pairwise distinct.
4. For each valid query $(N_i, M_i)$, the challenger computes $T_i \leftarrow \text{Tag}(K, N_i, M_i)$ and returns $T_i$ to $A$.

### Forgery

5. $A$ outputs a forgery $(N^*, M^*, T^*)$, where $N^* \in \mathcal{N}$, $M^* \in \mathcal{M}$, and $T^* \in \mathcal{T}$.

### Winning Condition

6. $A$ **wins** if both of the following hold:

   - **Verification succeeds:** $\text{Vfy}(K, N^*, M^*, T^*) = 1$.
   - **Freshness condition:** For every query $i \in \{1, \dots, q\}$, at least one of the following is true:
     1. $N^* \neq N_i$ (the nonce was never used), or
     2. $M^* \neq M_i$ (the nonce was used, but with a different message), or
     3. $T^* \neq T_i$ (for randomized taggers: the same nonce–message pair was queried, but with a different tag).

   Equivalently, $A$ loses if the verifier accepts $T^*$ for $(N^*, M^*)$ **and** $(N^*, M^*, T^*)$ exactly equals $(N_i, M_i, T_i)$ for some query $i$ — meaning the adversary merely replayed an already-returned tag.

### Advantage

The adversary's advantage is defined as:

$$
\text{Adv}^{\text{nb-suft-cma}}_{\Pi}(A) \;=\; \Pr\Big[\text{KGen};\; (N_1, M_1), \dots \xrightarrow{} (N^*, M^*, T^*) : A \text{ wins}\Big].
$$

The probability is taken over the key generation and the adversary's internal randomness.

## Security Definition

A nonce-based MAC scheme $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ is **secure** (NB-SUF-CMA secure) if for all PPT adversaries $A$,

$$
\text{Adv}^{\text{nb-suft-cma}}_{\Pi}(A)
$$

is negligible in $\lambda$.

## Remarks

- The nonce-repetition constraint means that the scheme provides **no security guarantees** if nonces are ever repeated under the same key. This is a fundamental property of nonce-based schemes (in contrast to deterministic MACs, which degrade gracefully with repeated messages).
- The freshness condition captures **strong unforgeability**: the adversary cannot produce a valid tag for any nonce–message pair that was not previously returned by the oracle in its entirety. If the tagger is deterministic, condition (3) is vacuous, and the adversary may only forge on either a new nonce or a new (nonce, message) combination.
- This notion is often abbreviated as **NB-CMA** or **NB-SUF-CMA**, depending on whether one emphasizes "chosen-message attack" or "strong unforgeability." The definition above covers the strong version.
