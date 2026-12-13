# Problem 1, Question G: Forging Valid MAC Tags in Incorrect Implementation

## Overview

The developer's incorrect implementation concatenates the PRF and $\\text{H}_{\\text{xpoly}}$ outputs to form the tag. We need to show that an adversary, given access to the tag oracle for just two chosen nonce and message pairs, can easily forge valid MAC tags for any message in this scheme.

## Analyzing the Incorrect Implementation

1. **Tag Algorithm:** The tag algorithm concatenates the PRF and $\\text{H}_{\\text{xpoly}}$ outputs:
   $$\\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \\parallel \\text{H}_{\\text{xpoly}}(K_2, M)$$  
   where $\\parallel$ denotes concatenation.

2. **Verification Algorithm:** The verification algorithm checks the concatenated tag by verifying both the PRF and $\\text{H}_{\\text{xpoly}}$ components.

## Forging Valid MAC Tags

1. **Adversary's Access:** The adversary has access to the tag oracle for two chosen nonce and message pairs. Let's denote these pairs as $(N_1, M_1)$ and $(N_2, M_2)$.

2. **Obtaining Tags:** The adversary obtains the tags for these pairs:
   $$T_1 = F(K_1, N_1) \\parallel \\text{H}_{\\text{xpoly}}(K_2, M_1)$$  
   $$T_2 = F(K_1, N_2) \\parallel \\text{H}_{\\text{xpoly}}(K_2, M_2)$$

3. **Extracting Components:** The adversary can extract the PRF and $\\text{H}_{\\text{xpoly}}$ components from the tags:
   $$F(K_1, N_1) \\text{ and } \\text{H}_{\\text{xpoly}}(K_2, M_1)$$  
   $$F(K_1, N_2) \\text{ and } \\text{H}_{\\text{xpoly}}(K_2, M_2)$$

4. **Solving for Keys:** The adversary can solve for the keys $K_1$ and $K_2$ using the extracted components. Since $\\text{H}_{\\text{xpoly}}$ is a polynomial function, the adversary can use the obtained values to solve for $K_2$. Similarly, the adversary can use the PRF components to solve for $K_1$.

5. **Forging Tags:** Once the adversary has the keys $K_1$ and $K_2$, they can forge valid MAC tags for any message $M$ and nonce $N$ by computing:
   $$\\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \\parallel \\text{H}_{\\text{xpoly}}(K_2, M)$$
