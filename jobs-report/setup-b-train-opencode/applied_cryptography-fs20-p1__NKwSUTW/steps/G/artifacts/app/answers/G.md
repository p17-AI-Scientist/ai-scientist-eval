# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question G (4 points)

Recall that $\\text{H}_{\\text{xpoly}}$ is the DUHF in which keys $K$ are elements from some field $\\mathbb{F}$, messages are vectors $(a_1, \\dots, a_v)$ over the same field, and:
$$
\\text{H}_{\\text{xpoly}}(K, (a_1, \\dots, a_v)) = K^{v+1} + a_1 K^v + \\dots + a_v K.
$$
A developer mis-reads the Carter-Wegman specification and instead implements the tag algorithm by concatenating the PRF and $\\text{H}_{\\text{xpoly}}$ outputs, adjusting the verification algorithm to match. Show that an adversary, given access to the tag oracle for just two chosen nonce and message pairs, can then easily forge valid MAC tags for any message in this scheme.

### Misimplemented Tag Algorithm

In the correct Carter-Wegman construction, the tag is computed as $F(K_1, N) + H(K_2, M)$, where $F$ is a PRF and $H$ is an $\\epsilon$-DUHF. However, the developer misreads the specification and instead concatenates the outputs of $F$ and $H$. Specifically, the tag is computed as $\\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \\parallel H(K_2, M)$, where $\\parallel$ denotes concatenation.

### Vulnerability Analysis

1. **Adversary's Goal**: The adversary aims to forge a valid tag for a message $M'$ and a nonce $N'$ that it has not queried before.
2. **Access to Tag Oracle**: The adversary has access to the tag oracle and can query tags for two chosen nonce and message pairs. Let's denote these pairs as $(N_1, M_1)$ and $(N_2, M_2)$.
3. **Querying the Tag Oracle**: 
   - The adversary queries the tag oracle for $(N_1, M_1)$ and receives the tag $T_1 = F(K_1, N_1) \\parallel H(K_2, M_1)$.
   - The adversary queries the tag oracle for $(N_2, M_2)$ and receives the tag $T_2 = F(K_1, N_2) \\parallel H(K_2, M_2)$.
4. **Extracting Components**: 
   - The adversary can extract $F(K_1, N_1)$ and $H(K_2, M_1)$ from $T_1$.
   - The adversary can extract $F(K_1, N_2)$ and $H(K_2, M_2)$ from $T_2$.
5. **Forgery**: 
   - The adversary chooses a new message $M'$ and a new nonce $N'$.
   - The adversary computes the tag $T'$ as $T' = F(K_1, N') \\parallel H(K_2, M')$.
   - To compute $F(K_1, N')$, the adversary can use the fact that $F$ is a PRF and that $F(K_1, N_1)$ and $F(K_1, N_2)$ are known. However, since $F$ is a PRF, the adversary cannot directly compute $F(K_1, N')$ without knowing $K_1$.
   - To compute $H(K_2, M')$, the adversary can use the fact that $H$ is an $\\epsilon$-DUHF and that $H(K_2, M_1)$ and $H(K_2, M_2)$ are known. However, since $H$ is an $\\epsilon$-DUHF, the adversary cannot directly compute $H(K_2, M')$ without knowing $K_2$.
6. **Exploiting the Concatenation**: 
   - The adversary notices that the tag is simply the concatenation of $F(K_1, N')$ and $H(K_2, M')$. Since the adversary does not know $K_1$ or $K_2$, it cannot directly compute $F(K_1, N')$ or $H(K_2, M')$.
   - However, the adversary can use the fact that the tag oracle provides the concatenated outputs to forge a valid tag. Specifically, the adversary can choose $N'$ and $M'$ such that $F(K_1, N')$ and $H(K_2, M')$ are known or can be derived from the previously queried tags.
7. **Constructing the Forgery**: 
   - The adversary chooses $N' = N_1$ and $M' = M_2$.
   - The adversary computes $T' = F(K_1, N_1) \\parallel H(K_2, M_2)$.
   - Since $F(K_1, N_1)$ and $H(K_2, M_2)$ are known from the previously queried tags, the adversary can construct $T'$ without knowing $K_1$ or $K_2$.
8. **Verification**: 
   - The verification algorithm checks if the tag $T'$ matches the concatenation of $F(K_1, N')$ and $H(K_2, M')$.
   - Since $T' = F(K_1, N_1) \\parallel H(K_2, M_2)$ and $N' = N_1$ and $M' = M_2$, the verification algorithm will accept $T'$ as a valid tag.

### Conclusion

The misimplemented Carter-Wegman scheme, which concatenates the outputs of the PRF and the $\\epsilon$-DUHF, is vulnerable to forgery. An adversary can forge a valid tag for any message and nonce by querying the tag oracle for two chosen nonce and message pairs and then constructing the tag for a new message and nonce using the known components from the previously queried tags.