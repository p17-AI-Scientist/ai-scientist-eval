# Solution to Problem 1G: Forging Valid MAC Tags in Misimplemented Carter-Wegman Scheme

In the misimplemented Carter-Wegman scheme, the tag algorithm concatenates the PRF and $\\text{H}_{\\text{xpoly}}$ outputs instead of adding them. We show that an adversary can easily forge valid MAC tags for any message given access to the tag oracle for just two chosen nonce and message pairs.

## Misimplemented Tag Algorithm

The misimplemented tag algorithm is defined as:

$$\\n    \\text{Tag}(K_1, K_2, N, M) = F(K_1, N) \\| \\text{H}_{\\text{xpoly}}(K_2, M),

where $F$ is the PRF, $\\text{H}_{\\text{xpoly}}$ is the DUHF, $K_1$ and $K_2$ are keys, $N$ is the nonce, and $M$ is the message.

## Forgery Attack

1. **Query the Tag Oracle**: The adversary queries the tag oracle with two chosen nonce and message pairs $(N_1, M_1)$ and $(N_2, M_2)$. The oracle returns the tags $T_1 = F(K_1, N_1) \\| \\text{H}_{\\text{xpoly}}(K_2, M_1)$ and $T_2 = F(K_1, N_2) \\| \\text{H}_{\\text{xpoly}}(K_2, M_2)$.
2. **Extract PRF and DUHF Outputs**: The adversary extracts the PRF and DUHF outputs from the tags:
   - $F_1 = F(K_1, N_1)$ and $H_1 = \\text{H}_{\\text{xpoly}}(K_2, M_1)$ from $T_1$.
   - $F_2 = F(K_1, N_2)$ and $H_2 = \\text{H}_{\\text{xpoly}}(K_2, M_2)$ from $T_2$.
3. **Choose a New Message**: The adversary chooses a new message $M^*$ for which they want to forge a valid tag.
4. **Compute the DUHF Output**: The adversary computes the DUHF output for the new message $M^*$ using the key $K_2$:
   $$\\n    H^* = \\text{H}_{\\text{xpoly}}(K_2, M^*) = K_2^{v+1} + a_1^* K_2^v + \\dots + a_v^* K_2.

5. **Forge the Tag**: The adversary forges the tag $T^*$ for the new message $M^*$ by concatenating the PRF output for a known nonce and the DUHF output for the new message. For example, the adversary can use the PRF output $F_1$ for nonce $N_1$ and concatenate it with $H^*$:
   $$\\n    T^* = F_1 \\| H^* = F(K_1, N_1) \\| \\text{H}_{\\text{xpoly}}(K_2, M^*).

## Why the Forgery Works

The misimplemented tag algorithm concatenates the PRF and DUHF outputs instead of adding them. This allows the adversary to reuse the PRF output for a known nonce and combine it with the DUHF output for a new message. Since the PRF output is independent of the message, the adversary can forge a valid tag for any message by combining a known PRF output with the DUHF output for the new message. The verification algorithm, which checks the concatenated tag, will accept the forged tag as valid.

## Conclusion

The misimplemented Carter-Wegman scheme, which concatenates the PRF and DUHF outputs, is vulnerable to forgery attacks. An adversary can easily forge valid MAC tags for any message given access to the tag oracle for just two chosen nonce and message pairs. This vulnerability arises from the independence of the PRF and DUHF outputs in the concatenated tag algorithm.