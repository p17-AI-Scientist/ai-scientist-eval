# Problem 1G: Exploiting the Misimplemented Carter-Wegman Scheme

To demonstrate how an adversary can forge valid MAC tags in the misimplemented Carter-Wegman scheme, let's analyze the flawed construction and the steps an adversary can take to exploit it.

## Misimplemented Carter-Wegman Construction

In the correct Carter-Wegman construction, the MAC tag is of the form $F(K_1, N) + H(K_2, M)$, where $+$ denotes the group operation on the set $\mathcal{T}$. However, the developer misreads the specification and instead concatenates the PRF and $H_{\text{xpoly}}$ outputs. The misimplemented tag algorithm is:

$$\n\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel \text{H}_{\text{xpoly}}(K_2, M)\n$$

where $\parallel$ denotes concatenation.

## Exploiting the Misimplemented Scheme

An adversary can exploit this misimplementation by querying the tag oracle with two carefully chosen nonce and message pairs. Here's how:

1. **Query the Tag Oracle**: The adversary queries the tag oracle with two nonce and message pairs $(N_1, M_1)$ and $(N_2, M_2)$. The tag oracle responds with the tags $T_1 = F(K_1, N_1) \parallel \text{H}_{\text{xpoly}}(K_2, M_1)$ and $T_2 = F(K_1, N_2) \parallel \text{H}_{\text{xpoly}}(K_2, M_2)$.
2. **Extract Components**: The adversary extracts the PRF and $H_{\text{xpoly}}$ components from the tags $T_1$ and $T_2$. Let $F_1 = F(K_1, N_1)$, $H_1 = \text{H}_{\text{xpoly}}(K_2, M_1)$, $F_2 = F(K_1, N_2)$, and $H_2 = \text{H}_{\text{xpoly}}(K_2, M_2)$.
3. **Solve for Keys**: The adversary solves the following system of equations to find the keys $K_1$ and $K_2$:
   $$\nF_1 \parallel H_1 = F(K_1, N_1) \parallel \text{H}_{\text{xpoly}}(K_2, M_1)\n$$   $$\nF_2 \parallel H_2 = F(K_1, N_2) \parallel \text{H}_{\text{xpoly}}(K_2, M_2)\n$$
   
   Since $F$ is a PRF, the adversary can use the values $F_1$ and $F_2$ to determine $K_1$. Similarly, the adversary can use the values $H_1$ and $H_2$ to determine $K_2$.
4. **Forge Tags**: Once the adversary has determined the keys $K_1$ and $K_2$, it can forge valid MAC tags for any message $M$ and nonce $N$ by computing:
   $$\n\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel \text{H}_{\text{xpoly}}(K_2, M)\n$$

### Answer to Problem 1G

To summarize, an adversary can exploit the misimplemented Carter-Wegman scheme by querying the tag oracle with two carefully chosen nonce and message pairs. The adversary extracts the PRF and $H_{\text{xpoly}}$ components from the tags, solves for the keys $K_1$ and $K_2$, and then forges valid MAC tags for any message and nonce. This demonstrates that the misimplemented scheme is insecure and can be easily broken by an adversary with access to the tag oracle.