# Problem 1, Question G: Forging Valid MAC Tags in Misimplemented Carter-Wegman Scheme

## Misimplemented Construction

In the correct Carter-Wegman construction, the tag is computed as:
$$\n\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M)\n$$  
where $F$ is a PRF and $H$ is a DUHF.

In the misimplemented construction, the tag is computed by concatenating the PRF and DUHF outputs:
$$\n\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel H(K_2, M)\n$$  
where $\parallel$ denotes concatenation.

## Adversary's Strategy

1. **Query the Tag Oracle:**
   - The adversary queries the tag oracle with two chosen nonce and message pairs:
     - $(N_1, M_1)$
     - $(N_2, M_2)$

   The tag oracle responds with the tags:
   - $T_1 = F(K_1, N_1) \parallel H(K_2, M_1)$
   - $T_2 = F(K_1, N_2) \parallel H(K_2, M_2)$

2. **Extract PRF and DUHF Outputs:**
   - The adversary extracts the PRF and DUHF outputs from the tags:
     - $F(K_1, N_1)$ and $H(K_2, M_1)$ from $T_1$
     - $F(K_1, N_2)$ and $H(K_2, M_2)$ from $T_2$

3. **Solve for the Key:**
   - The adversary uses the extracted outputs to solve for the keys $K_1$ and $K_2$. Since $\text{H}_{\text{xpoly}}$ is a polynomial function, the adversary can set up a system of equations to solve for $K_2$:
     $$\n     \begin{cases}\n     H(K_2, M_1) = K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2 \\\n     H(K_2, M_2) = K_2^{v+1} + b_1 K_2^v + \dots + b_v K_2\n     \end{cases}\n     $$
     where $(a_1, \dots, a_v)$ and $(b_1, \dots, b_v)$ are the message vectors for $M_1$ and $M_2$, respectively.

   - Similarly, the adversary can solve for $K_1$ using the PRF outputs $F(K_1, N_1)$ and $F(K_1, N_2)$.

4. **Forge a Valid Tag:**
   - Once the adversary has solved for $K_1$ and $K_2$, they can compute the tag for any message $M$ and nonce $N$ as:
     $$\n     \text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel H(K_2, M)\n     $$
