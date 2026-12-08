

In a properly implemented Carter-Wegman MAC, the PRF output and the DUHF output are combined in a group (typically via addition) so that the PRF acts as a one-time mask for the hash value. By concatenating them instead, the adversary can recover the hash key directly, completely bypassing the security guarantees.

**Attack Description:**

1. **Tag Structure:** The flawed tag for a nonce $N$ and message $M$ is $T = (T_{\text{PRF}}, T_{\text{HASH}}) = (F(K_1, N) \mathbin\| \text{H}_{\text{xpoly}}(K_2, M))$. Verification checks each component independently.

2. **Oracle Queries:** The adversary chooses two messages of length $v=1$, specifically $M_1 = (a_1)$ and $M_2 = (a_2)$, where $a_1 \neq a_2$. The adversary queries the tag oracle for $(N_1, M_1)$ and $(N_2, M_2)$ (the choice of nonces does not affect the hash attack). They receive:
   $$ T_1 = (F(K_1, N_1), \; h_1) \quad \text{where } h_1 = K_2^2 + a_1 K_2 $$
   $$ T_2 = (F(K_1, N_2), \; h_2) \quad \text{where } h_2 = K_2^2 + a_2 K_2 $$

3. **Key Recovery:** The adversary computes the difference between the two hash outputs:
   $$ h_1 - h_2 = (K_2^2 + a_1 K_2) - (K_2^2 + a_2 K_2) = (a_1 - a_2)K_2 $$
   Since the messages are chosen from a field $\mathbb{F}$ and $a_1 \neq a_2$, the term $(a_1 - a_2)$ is invertible. The adversary recovers the hash key:
   $$ K_2 = (h_1 - h_2)(a_1 - a_2)^{-1} $$

4. **Forgery:** For any target message $M^* = (a^*)$, the adversary computes the corresponding hash value $h^* = \text{H}_{\text{xpoly}}(K_2, M^*) = K_2^2 + a^* K_2$. The adversary then forges a valid tag under the previously used nonce $N_1$ as:
   $$ T^* = (F(K_1, N_1), \; h^*) $$

Since the verification algorithm checks that the first component matches $F(K_1, N^*)$ and the second component matches $\text{H}_{\text{xpoly}}(K_2, M^*)$, the forged tag $T^*$ will be accepted. This demonstrates that concatenating the outputs rather than adding them in a group completely breaks the MAC, as the DUHF's key can be trivially extracted from just two queries.