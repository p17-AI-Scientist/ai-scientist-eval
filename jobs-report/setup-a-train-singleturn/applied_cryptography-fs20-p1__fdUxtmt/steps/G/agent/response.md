

### Solution to Question G

**Flawed Scheme Analysis**
In the misimplemented scheme, the MAC tag for a nonce $N$ and message $M$ is formed by simple concatenation:
$$T = T_{\text{PRF}} \parallel T_{\text{HASH}} = F(K_1, N) \parallel \text{H}_{\text{xpoly}}(K_2, M)$$
For $\text{H}_{\text{xpoly}}$ with message length $v=1$ (i.e., $M = a \in \mathbb{F}$), the hash output is:
$$T_{\text{HASH}} = K_2^2 + a K_2$$
The verification algorithm simply checks if the first half of the tag matches $F(K_1, N)$ and the second half matches $\text{H}_{\text{xpoly}}(K_2, M)$.

**Adversary's Forgery Strategy**
The adversary $\mathcal{A}$ proceeds as follows:

1. **Queries:** $\mathcal{A}$ chooses a nonce $N$ and two distinct messages $M_1, M_2 \in \mathbb{F}$. It queries the tag oracle for both pairs $(N, M_1)$ and $(N, M_2)$, receiving tags:
   $$T^{(1)} = F(K_1, N) \parallel (K_2^2 + M_1 K_2)$$
   $$T^{(2)} = F(K_1, N) \parallel (K_2^2 + M_2 K_2)$$

2. **Parsing & Extraction:** $\mathcal{A}$ splits each tag into its PRF and hash components. Let $U = F(K_1, N)$ be the common PRF component (identical in both tags since the nonce is fixed). The adversary extracts the hash components:
   $$h_1 = K_2^2 + M_1 K_2$$
   $$h_2 = K_2^2 + M_2 K_2$$

3. **Key Recovery:** Since the construction is linear in the message coefficient, $\mathcal{A}$ computes the difference:
   $$h_1 - h_2 = (K_2^2 + M_1 K_2) - (K_2^2 + M_2 K_2) = (M_1 - M_2)K_2$$
   Because $\mathcal{A}$ chose $M_1 \neq M_2$, $(M_1 - M_2)$ is invertible in the field. $\mathcal{A}$ computes:
   $$K_2 = (h_1 - h_2)(M_1 - M_2)^{-1}$$
   This recovers the secret hash key $K_2$ completely.

4. **Forgery:** For any target message $M^* \in \mathbb{F}$, $\mathcal{A}$ computes the corresponding valid hash component:
   $$h^* = K_2^2 + M^* K_2$$
   $\mathcal{A}$ then constructs the forged tag:
   $$T^* = U \parallel h^* = F(K_1, N) \parallel (K_2^2 + M^* K_2)$$
   $\mathcal{A}$ outputs the forgery $(N, M^*, T^*)$.

**Validity Check**
During verification, the algorithm computes $F(K_1, N)$ and checks it against $U$, which matches by construction. It then computes $\text{H}_{\text{xpoly}}(K_2, M^*) = K_2^2 + M^* K_2$ and checks it against $h^*$. Since $K_2$ was correctly recovered, this equality holds perfectly. Thus, $T^*$ is a valid MAC tag for $M^*$ with probability 1.

**Why Concatenation Breaks Carter-Wegman**
The security of the Carter-Wegman construction relies on combining the PRF and hash outputs using a group operation (typically addition or XOR), not concatenation. 
* **In the correct scheme ($T = F(K_1, N) + H(K_2, M)$):** The hash output cryptographically masks the PRF output. Even if the adversary learns $T$, they cannot isolate $H(K_2, M)$ to solve for $K_2$ because $F(K_1, N)$ is pseudorandom and unknown. The $\epsilon$-DUHF property ensures that learning one tag gives negligible information about tags for other messages/nonces.
* **In the flawed scheme ($T = F \parallel H$):** The two components are completely independent and observable. The PRF part $F(K_1, N)$ acts as a constant one-time pad that can be trivially peeled off. Once isolated, the linearity of $\text{H}_{\text{xpoly}}$ in the message coefficients allows the adversary to set up a system of linear equations. Two queries with the same nonce provide two equations that easily solve for $K_2$, completely breaking the scheme and allowing trivial forgeries for any message.