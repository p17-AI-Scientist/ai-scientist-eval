

# Problem 1, Question D: Syntax and Correctness of Nonce-Based MAC

## 1. Syntax

A nonce-based Message Authentication Code (MAC) scheme $\Pi = (KGen, Tag, Vfy)$ consists of three algorithms defined over specific domains and ranges:

*   **Key Generation ($KGen$):**
    *   **Input:** The security parameter $\lambda$ (typically given as the unary string $1^\lambda$).
    *   **Output:** A secret key $K$ from the key space $\mathcal{K}$.
    *   **Description:** $K \xleftarrow{R} \mathcal{K}$ (sampled uniformly at random).

*   **Tagging ($Tag$):**
    *   **Input:** A secret key $K \in \mathcal{K}$, a nonce $N \in \mathcal{N}$ (from the nonce space), and a message $M \in \mathcal{M}$ (from the message space).
    *   **Output:** A tag $T \in \mathcal{T}$ (from the tag space).
    *   **Description:** $T \leftarrow Tag(K, N, M)$.

*   **Verification ($Vfy$):**
    *   **Input:** A secret key $K \in \mathcal{K}$, a nonce $N \in \mathcal{N}$, a message $M \in \mathcal{M}$, and a candidate tag $T \in \mathcal{T}$.
    *   **Output:** A bit $b \in \{0, 1\}$, where $1$ represents "Accept" and $0$ represents "Reject".
    *   **Description:** $b \leftarrow Vfy(K, N, M, T)$.

## 2. Correctness

A nonce-based MAC scheme is defined as **correct** if an honest sender generating a tag using the Tag algorithm results in a tag that the Verification algorithm accepts. This must hold for all valid keys, nonces, and messages.

Formally, for all $\lambda \in \mathbb{N}$, if $K \leftarrow KGen(1^\lambda)$, then for all $N \in \mathcal{N}$ and all $M \in \mathcal{M}$:
$$ Vfy(K, N, M, Tag(K, N, M)) = 1 $$