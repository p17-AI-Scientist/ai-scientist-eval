The Carter-Wegman construction combines a PRF $F$ and an $\epsilon$-DUHF $H$ to create a nonce-based MAC scheme. The security of this construction relies on the properties of both $F$ and $H$. Let's consider the two cases for forgery:

### Case i: Forgery for a New Nonce
When the adversary outputs a forgery for a nonce $N^*$ that was not used in any of its tag oracle queries, the tag is of the form $F(K_1, N^*) + H(K_2, M^*)$. Since $N^*$ is new, the adversary has no information about $F(K_1, N^*)$. The PRF $F$ ensures that $F(K_1, N^*)$ is pseudorandom and independent of any other tags. Therefore, the adversary cannot compute $F(K_1, N^*)$ without knowing $K_1$.

The $\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M^*) - \delta$ is unlikely to be equal to $H(K_2, M)$ for any message $M$ that the adversary has seen before, where $\delta = F(K_1, N^*)$. The probability of this happening is bounded by $\epsilon$. Thus, the adversary cannot forge a valid tag for a new nonce without breaking the PRF or the $\epsilon$-DUHF.

### Case ii: Forgery for a Used Nonce
When the adversary outputs a forgery for a nonce $N$ that was previously used in one of its tag oracle queries, the tag is of the form $F(K_1, N) + H(K_2, M^*)$. The adversary has seen $F(K_1, N)$ before, but it does not know $K_1$ or $K_2$.

The $\epsilon$-DUHF $H$ ensures that $H(K_2, M^*)$ is unpredictable given $H(K_2, M)$ for any other message $M$. The difference $H(K_2, M^*) - H(K_2, M)$ is unlikely to be equal to any fixed $\delta$ unless the adversary can break the $\epsilon$-DUHF. Therefore, the adversary cannot compute a valid tag for a used nonce without breaking the $\epsilon$-DUHF.

In summary, the Carter-Wegman construction is secure because the PRF $F$ ensures that the tags are pseudorandom and independent, while the $\epsilon$-DUHF $H$ ensures that the differences between tags are unpredictable. This combination makes it difficult for the adversary to forge a valid tag, whether for a new nonce or a used nonce.
