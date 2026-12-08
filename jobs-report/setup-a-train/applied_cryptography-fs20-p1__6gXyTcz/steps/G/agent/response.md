

# Problem 1, Question G: Forgery Attack on Concatenated Carter-Wegman MAC

## Attack Description
The developer's mis-implementation constructs the tag as a concatenation:
$$ T = F(K_1, N) \parallel H(K_2, M) $$
whereas the correct Carter-Wegman construction uses group addition: $T = F(K_1, N) + H(K_2, M)$. This small change completely breaks the information-theoretic security of the hash component when nonces are reused.

An adversary $A$ can forge a valid tag for any message with just two tag oracle queries as follows:

1.  **Chosen Queries:** The adversary chooses a nonce $N$ and two distinct messages $M_1$ and $M_2$. They query the tag oracle for these pairs:
    *   $(N, M_1) \rightarrow T_1 = F(K_1, N) \parallel H(K_2, M_1)$
    *   $(N, M_2) \rightarrow T_2 = F(K_1, N) \parallel H(K_2, M_2)$

2.  **Extraction:** Since the PRF output $F(K_1, N)$ and the hash output $H(K_2, M)$ are concatenated, the adversary knows the exact length of the PRF output. They can split $T_1$ and $T_2$ to directly extract the raw DUHF values:
    $$ h_1 = H(K_2, M_1) \quad \text{and} \quad h_2 = H(K_2, M_2) $$
    They also extract the masked PRF value $C = F(K_1, N)$.

3.  **Key Recovery / Interpolation:** The hash function $\text{H}_{\text{xpoly}}$ is an algebraic polynomial in the key $K_2$. For example, if the message length parameter $v=1$, the hash evaluates to $H(K_2, M) = K_2^2 + a_1 K_2$. Having two evaluations $(a_1, h_1)$ and $(b_1, h_2)$ allows the adversary to solve for $K_2$ algebraically (e.g., by subtracting the two equations to eliminate the $K_2^2$ term, yielding $K_2 = (h_1 - h_2)/(a_1 - b_1)$). For higher degrees, the loss of the PRF masking turns the problem from an information-theoretically hard difference estimation into a system of equations that can be solved or approximated to find valid $K_2$ candidates.

4.  **Forgery:** Once the adversary has determined $K_2$ (or a valid candidate), they can compute the hash for any new message $M^*$: $h^* = H(K_2, M^*)$. They then construct the forged tag:
    $$ T^* = C \parallel h^* = F(K_1, N) \parallel H(K_2, M^*) $$
    Outputting $(N, M^*, T^*)$ will be accepted by the verification algorithm.

## Why Addition Saves the Scheme
In the correct Carter-Wegman scheme using addition ($T = F + H$), reusing the nonce allows the adversary to compute the *difference* $T_1 - T_2 = H(K_2, M_1) - H(K_2, M_2)$. By the definition of the $\epsilon$-DUHF, this difference is computationally unpredictable ($\leq \epsilon$), meaning the adversary gains no useful information about $H(K_2, M^*)$ for new messages. Concatenation removes this masking property, exposing the raw polynomial evaluations and allowing algebraic key recovery.