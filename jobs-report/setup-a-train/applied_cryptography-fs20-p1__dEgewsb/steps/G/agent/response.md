

## Question G

The insecurity of concatenating the PRF and hash outputs stems from the fact that it removes the masking property of the Carter-Wegman construction. Instead of $T = F(K_1, N) \oplus H(K_2, M)$, which binds the message-dependent hash to a pseudorandom nonce-dependent mask, concatenation yields $T = F(K_1, N) \parallel H(K_2, M)$. This reveals both components independently.

The adversary can forge a valid tag for *any* message using the following steps:

1. **Oracle Queries:** The adversary chooses a single nonce $N$ and two simple messages $M_1 = (0)$ and $M_2 = (1)$. They query the tag oracle to obtain:
   $$ T_1 = F(K_1, N) \parallel H(K_2, M_1) = U \parallel V_1 $$
   $$ T_2 = F(K_1, N) \parallel H(K_2, M_2) = U \parallel V_2 $$
   where $U = F(K_1, N)$, $V_1 = H(K_2, M_1)$, and $V_2 = H(K_2, M_2)$.

2. **Key Recovery:** By parsing the tags, the adversary extracts $U$, $V_1$, and $V_2$. Using the definition of $\text{H}_{\text{xpoly}}$, they know:
   $$ V_1 = K_2^{1+1} + 0 \cdot K_2^1 = K_2^2 $$
   $$ V_2 = K_2^{1+1} + 1 \cdot K_2^1 = K_2^2 + K_2 $$
   The adversary can now easily solve for the hash key $K_2$:
   $$ K_2 = V_2 - V_1 $$

3. **Forgery:** For any target message $M^* = (a_1, \dots, a_v)$ under the same nonce $N$, the adversary computes the required hash output $V^*$ using the recovered key:
   $$ V^* = K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2 $$
   They then construct the forged tag as $T^* = U \parallel V^*$.

4. **Verification:** When the verifier checks $T^*$ for $(N, M^*)$, it computes $F(K_1, N) \parallel H(K_2, M^*)$. Since $U = F(K_1, N)$ and $V^* = H(K_2, M^*)$, the verification passes with probability 1. Since $M^*$ was never queried to the oracle, this constitutes a successful strong forgery.

Thus, concatenating the outputs breaks the scheme completely because it exposes the PRF output (allowing the adversary to know the exact mask for a given nonce) and exposes the hash evaluations (allowing a linear adversary to recover the hash key and compute valid tags for arbitrary messages).