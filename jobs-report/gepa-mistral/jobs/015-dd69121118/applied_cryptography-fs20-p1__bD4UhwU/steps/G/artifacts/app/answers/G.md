# Problem 1, Question G: Forging Valid MAC Tags in Misimplemented Carter-Wegman Scheme

In the misimplemented Carter-Wegman scheme, the tag algorithm concatenates the PRF and $\text{H}_{\text{xpoly}}$ outputs instead of adding them. Specifically, the tag is of the form $(F(K_1, N), \text{H}_{\text{xpoly}}(K_2, M))$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. We show that an adversary, given access to the tag oracle for just two chosen nonce and message pairs, can easily forge valid MAC tags for any message in this scheme.

## Adversary's Strategy

1. **Query the Tag Oracle**: The adversary queries the tag oracle with two chosen nonce and message pairs $(N_1, M_1)$ and $(N_2, M_2)$. The tag oracle responds with the tags $(T_1, U_1) = (F(K_1, N_1), \text{H}_{\text{xpoly}}(K_2, M_1))$ and $(T_2, U_2) = (F(K_1, N_2), \text{H}_{\text{xpoly}}(K_2, M_2))$.

2. **Extract the PRF and DUHF Outputs**: The adversary extracts the PRF outputs $T_1$ and $T_2$ and the DUHF outputs $U_1$ and $U_2$ from the tags.

3. **Solve for the Keys**: The adversary solves the system of equations to find the keys $K_1$ and $K_2$. Specifically, the adversary solves the following equations:
   - $U_1 = K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2$ for message $M_1 = (a_1, \dots, a_v)$.
   - $U_2 = K_2^{v+1} + b_1 K_2^v + \dots + b_v K_2$ for message $M_2 = (b_1, \dots, b_v)$.

   Since the adversary knows the messages $M_1$ and $M_2$, it can solve these equations to find the key $K_2$.

4. **Forging Valid MAC Tags**: Once the adversary has the key $K_2$, it can forge valid MAC tags for any message $M^*$ by computing $\text{H}_{\text{xpoly}}(K_2, M^*)$. The adversary can then concatenate a random value for the PRF output with the computed DUHF output to create a valid tag $(T^*, U^*) = (R, \text{H}_{\text{xpoly}}(K_2, M^*))$, where $R$ is a random value.

## Explanation

The misimplemented Carter-Wegman scheme is insecure because the adversary can extract the key $K_2$ from the DUHF outputs of just two chosen nonce and message pairs. Once the adversary has the key $K_2$, it can forge valid MAC tags for any message by computing the DUHF output for that message. The concatenation of the PRF and DUHF outputs in the misimplemented scheme does not provide the security guarantees of the original Carter-Wegman construction, where the PRF and DUHF outputs are added together.

In the original Carter-Wegman construction, the security of the MAC scheme relies on the security of the PRF and the $\epsilon$-DUHF. The PRF ensures that the tags are pseudorandom and indistinguishable from uniformly random values, while the $\epsilon$-DUHF ensures that the probability of finding a valid forgery is at most $\epsilon$. The misimplemented scheme does not provide these security guarantees, making it vulnerable to forgery attacks.