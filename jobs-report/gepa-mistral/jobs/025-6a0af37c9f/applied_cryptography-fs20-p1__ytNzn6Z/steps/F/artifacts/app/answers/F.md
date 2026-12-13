# Problem 1, Question F: Security of Carter-Wegman MAC

The Carter-Wegman construction combines a pseudorandom function (PRF) $F$ and an $\epsilon$-Difference Unpredictable Hash Function ($\epsilon$-DUHF) $H$ to create a nonce-based MAC scheme. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. We analyze the security of this MAC scheme by considering two cases: forgery with a new nonce and forgery with a used nonce.

## Case i: Forgery with a New Nonce

When the adversary outputs a forgery for a nonce not used in any of its tag oracle queries, the security relies on the properties of the PRF $F$:

1. **PRF Security**: The PRF $F(K_1, N)$ ensures that the output is pseudorandom and indistinguishable from a uniformly random value. This property prevents the adversary from predicting the value of $F(K_1, N)$ for a new nonce $N$.

2. **Collision Resistance**: The $\epsilon$-DUHF $H(K_2, M)$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property prevents the adversary from finding a collision or predicting the hash value for a new message.

The combination of these properties ensures that the adversary cannot produce a valid forgery for a new nonce without knowing the secret keys $K_1$ and $K_2$.

## Case ii: Forgery with a Used Nonce

When the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries, the security relies on the properties of the $\epsilon$-DUHF $H$:

1. **Difference Unpredictability**: The $\epsilon$-DUHF $H(K_2, M)$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property prevents the adversary from computing the difference between the hash values of two messages and using it to forge a valid tag.

2. **Key Independence**: The keys $K_1$ and $K_2$ are independent, ensuring that the adversary cannot use the knowledge of $F(K_1, N)$ to compute $H(K_2, M)$ or vice versa. This property prevents the adversary from combining the information from multiple tag queries to produce a valid forgery.

The combination of these properties ensures that the adversary cannot produce a valid forgery for a used nonce without knowing the secret keys $K_1$ and $K_2$.

## Conclusion

The Carter-Wegman construction is secure because it combines the pseudorandomness of the PRF $F$ and the difference unpredictability of the $\epsilon$-DUHF $H$. This combination ensures that the adversary cannot produce a valid forgery, whether for a new nonce or a used nonce, without knowing the secret keys. The security of the scheme relies on the properties of both components and their independent keys.
