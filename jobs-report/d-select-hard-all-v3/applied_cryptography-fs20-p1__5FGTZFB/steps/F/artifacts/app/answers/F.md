# Answer to Question F

The Carter-Wegman construction combines a pseudorandom function (PRF) $F$ with an $\\epsilon$-Difference Unpredictable Hash Function ($\\epsilon$-DUHF) $H$ to create a nonce-based MAC scheme. The security of this MAC can be understood by examining two cases:

### i) Forgery for a Nonce Not Used in Any Tag Oracle Queries

1. **Structure of the MAC**: The MAC tag is of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys.

2. **Security of the PRF**: The PRF $F$ ensures that $F(K_1, N)$ is pseudorandom. This means that without knowledge of $K_1$, an adversary cannot predict $F(K_1, N)$ for a new nonce $N$.

3. **Security of the $\\epsilon$-DUHF**: The $\\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property is crucial for the security of the MAC.

4. **Combined Security**: To forge a valid tag for a new nonce $N$, the adversary would need to guess both $F(K_1, N)$ and $H(K_2, M)$ correctly. Since $F$ is a PRF and $H$ is an $\\epsilon$-DUHF, the probability of successfully guessing these values is negligible. Specifically, the probability is bounded by the sum of the advantages of breaking the PRF and the $\\epsilon$-DUHF.

### ii) Forgery for a Nonce That Was Previously Used in One of Its Tag Oracle Queries

1. **Nonce Reuse**: If the adversary tries to forge a tag for a nonce $N$ that was previously used, it must produce a different message $M'$ such that $F(K_1, N) + H(K_2, M')$ is a valid tag.

2. **Difference Unpredictability**: The $\\epsilon$-DUHF $H$ ensures that $H(K_2, M) - H(K_2, M')$ is unpredictable. This means that even if the adversary knows $H(K_2, M)$ for some message $M$, it cannot compute $H(K_2, M')$ for a different message $M'$ without knowledge of $K_2$.

3. **Security Reduction**: The security of the MAC in this case reduces to the security of the $\\epsilon$-DUHF. The adversary's advantage in forging a tag is bounded by $\\epsilon$, the difference unpredictability parameter of $H$.

### Conclusion

The Carter-Wegman MAC is secure because it combines the pseudorandomness of the PRF $F$ with the difference unpredictability of the $\\epsilon$-DUHF $H$. This combination ensures that an adversary cannot forge valid tags, whether for new nonces or previously used nonces, without knowledge of the secret keys $K_1$ and $K_2$. The security is formally captured by the sum of the advantages of breaking the PRF and the $\\epsilon$-DUHF.