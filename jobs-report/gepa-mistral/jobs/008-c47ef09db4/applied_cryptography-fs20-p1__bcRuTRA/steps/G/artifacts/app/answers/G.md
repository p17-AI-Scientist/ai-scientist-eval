# Problem 1, Question G

## Misimplemented Carter-Wegman Scheme

In the misimplemented Carter-Wegman scheme, the developer concatenates the PRF and $H_{xpoly}$ outputs instead of adding them. The tag algorithm is defined as:
$$\n\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel \text{H}_{xpoly}(K_2, M)\n$$\nwhere $\parallel$ denotes concatenation.

## Adversary's Strategy

An adversary, given access to the tag oracle for just two chosen nonce and message pairs, can easily forge valid MAC tags for any message in this scheme. Here's how:

1. **Query the Tag Oracle**: The adversary queries the tag oracle with two chosen nonce and message pairs $(N_1, M_1)$ and $(N_2, M_2)$. The adversary receives the corresponding tags $T_1 = F(K_1, N_1) \parallel \text{H}_{xpoly}(K_2, M_1)$ and $T_2 = F(K_1, N_2) \parallel \text{H}_{xpoly}(K_2, M_2)$.

2. **Extract PRF and DUHF Outputs**: The adversary can extract the PRF and DUHF outputs from the tags by splitting the concatenated values. Let $T_1 = (F_1, H_1)$ and $T_2 = (F_2, H_2)$, where $F_1 = F(K_1, N_1)$, $H_1 = \text{H}_{xpoly}(K_2, M_1)$, $F_2 = F(K_1, N_2)$, and $H_2 = \text{H}_{xpoly}(K_2, M_2)$.

3. **Deduce the Keys**: The adversary can deduce the keys $K_1$ and $K_2$ by solving the equations derived from the PRF and DUHF outputs. Specifically:
   - For the PRF $F$, the adversary can solve for $K_1$ using the known values $F_1$ and $F_2$.
   - For the DUHF $H_{xpoly}$, the adversary can solve for $K_2$ using the known values $H_1$ and $H_2$.

4. **Forge Valid MAC Tags**: Once the adversary has deduced the keys $K_1$ and $K_2$, they can forge valid MAC tags for any message $M$ and nonce $N$ by computing:
   $$\n   \text{Tag}(K_1, K_2, N, M) = F(K_1, N) \parallel \text{H}_{xpoly}(K_2, M)\n   $$

## Conclusion

The misimplemented Carter-Wegman scheme is vulnerable to forgery attacks. An adversary can easily deduce the keys $K_1$ and $K_2$ by querying the tag oracle with just two chosen nonce and message pairs. Once the keys are deduced, the adversary can forge valid MAC tags for any message, compromising the security of the scheme.