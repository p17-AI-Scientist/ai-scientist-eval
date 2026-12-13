# Problem 1, Question G: Forging MAC Tags in Incorrect Carter-Wegman Implementation

The $\text{H}_{\text{xpoly}}$ DUHF is defined as:
$$\n\text{H}_{\text{xpoly}}(K, (a_1, \dots, a_v)) = K^{v+1} + a_1 K^v + \dots + a_v K\n$$\nwhere $K$ is an element from some field $\mathbb{F}$, and messages are vectors $(a_1, \dots, a_v)$ over the same field.

## Incorrect Implementation

A developer misreads the Carter-Wegman specification and implements the tag algorithm by concatenating the PRF and $\text{H}_{\text{xpoly}}$ outputs:
$$\n\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel \text{H}_{\text{xpoly}}(K_2, M)\n$$\nwhere $\parallel$ denotes concatenation.

## Forging Valid MAC Tags

An adversary can exploit this incorrect implementation to forge valid MAC tags for any message using the following steps:

1. **Query the Tag Oracle**: The adversary queries the tag oracle for two chosen nonce and message pairs $(N_1, M_1)$ and $(N_2, M_2)$, receiving the corresponding tags $T_1$ and $T_2$.

2. **Extract PRF and DUHF Outputs**: The adversary extracts the PRF and DUHF outputs from the concatenated tags:
   - $T_1 = F(K_1, N_1) \parallel \text{H}_{\text{xpoly}}(K_2, M_1) = (F_1, H_1)$
   - $T_2 = F(K_1, N_2) \parallel \text{H}_{\text{xpoly}}(K_2, M_2) = (F_2, H_2)$

3. **Solve for the Keys**: The adversary solves the following system of equations to find the keys $K_1$ and $K_2$:
   - $F_1 = F(K_1, N_1)$
   - $H_1 = \text{H}_{\text{xpoly}}(K_2, M_1) = K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2$
   - $H_2 = \text{H}_{\text{xpoly}}(K_2, M_2) = K_2^{v+1} + b_1 K_2^v + \dots + b_v K_2$

   Since $M_1$ and $M_2$ are chosen by the adversary, they can be selected such that the system of equations is solvable for $K_2$. Once $K_2$ is found, $K_1$ can be derived from $F_1 = F(K_1, N_1)$.

4. **Forge Valid MAC Tags**: With the keys $K_1$ and $K_2$ known, the adversary can forge valid MAC tags for any message $M$ and nonce $N$:
   - Compute $F(K_1, N)$ using the PRF.
   - Compute $\text{H}_{\text{xpoly}}(K_2, M)$ using the DUHF.
   - Concatenate the results to form the forged tag $T = F(K_1, N) \parallel \text{H}_{\text{xpoly}}(K_2, M)$.

## Conclusion

The incorrect implementation of the Carter-Wegman MAC scheme, which concatenates the PRF and DUHF outputs, allows an adversary to forge valid MAC tags for any message using access to the tag oracle for just two chosen nonce and message pairs. This vulnerability arises because the concatenation of the PRF and DUHF outputs reveals the internal structure of the tags, enabling the adversary to solve for the secret keys and forge valid tags.
