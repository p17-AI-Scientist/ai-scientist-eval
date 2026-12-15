# Problem 1, Question G

To demonstrate how an adversary can forge valid MAC tags in the misimplemented Carter-Wegman scheme, let's analyze the flawed construction and the resulting security vulnerabilities.

## Misimplemented Construction

In the correct Carter-Wegman construction, the MAC tag is computed as:
$$\n\\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M)
$$
where $F$ is a PRF and $H$ is an $\\epsilon$-DUHF.

In the misimplemented scheme, the developer concatenates the PRF and $\\text{H}_{\\text{xpoly}}$ outputs instead of adding them:
$$\n\\text{Tag}_{\\text{flawed}}(K_1, K_2, N, M) = F(K_1, N) \\parallel H(K_2, M)
$$
where $\\parallel$ denotes concatenation.

## Security Vulnerability

The concatenation of the PRF and $\\text{H}_{\\text{xpoly}}$ outputs introduces a significant security vulnerability. Specifically, the adversary can exploit the linearity of the $\\text{H}_{\\text{xpoly}}$ function to forge valid MAC tags.

## Forgery Attack

1. **Query the Tag Oracle**: The adversary queries the tag oracle for two chosen nonce and message pairs $(N_1, M_1)$ and $(N_2, M_2)$. The tag oracle returns the tags:
   $$\n   T_1 = F(K_1, N_1) \\parallel H(K_2, M_1)
   $$
   $$\n   T_2 = F(K_1, N_2) \\parallel H(K_2, M_2)
   $$

2. **Extract Components**: The adversary extracts the PRF and $\\text{H}_{\\text{xpoly}}$ components from the tags:
   $$\n   (F_1, H_1) = (F(K_1, N_1), H(K_2, M_1))
   $$
   $$\n   (F_2, H_2) = (F(K_1, N_2), H(K_2, M_2))
   $$

3. **Compute Differences**: The adversary computes the differences between the $\\text{H}_{\\text{xpoly}}$ components:
   $$\n   \\Delta H = H_2 - H_1
   $$

4. **Forge a New Tag**: The adversary chooses a new message $M^*$ and computes the corresponding $\\text{H}_{\\text{xpoly}}$ value:
   $$\n   H^* = H(K_2, M^*)
   $$

5. **Construct the Forged Tag**: The adversary constructs the forged tag by concatenating the PRF component from one of the original tags and the computed $\\text{H}_{\\text{xpoly}}$ value for the new message:
   $$\n   T^* = F_1 \\parallel H^*
   $$

6. **Verification**: The verification algorithm will accept the forged tag $T^*$ because the $\\text{H}_{\\text{xpoly}}$ component $H^*$ is valid for the message $M^*$, and the PRF component $F_1$ is valid for the nonce $N_1$.

## Explanation

The adversary can forge a valid MAC tag for any message $M^*$ by leveraging the linearity of the $\\text{H}_{\\text{xpoly}}$ function. Since the PRF and $\\text{H}_{\\text{xpoly}}$ outputs are concatenated rather than added, the adversary can independently manipulate the $\\text{H}_{\\text{xpoly}}$ component to create a valid tag for a new message. This exploit demonstrates the critical importance of correctly implementing the Carter-Wegman construction to ensure the security of the MAC scheme.
