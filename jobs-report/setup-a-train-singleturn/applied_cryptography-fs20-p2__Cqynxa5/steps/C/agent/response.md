

### Generic Security in Composition
In the context of composing cryptographic primitives, a construction is said to be **generically secure** if its security guarantee holds for *any* secure instantiation of the underlying building blocks, and if there exists a **generic (black-box) reduction** from an adversary breaking the composition to an adversary breaking at least one of the components. Formally, a composition is generically secure if for every IND-CPA secure encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ and every EUF-CMA secure MAC scheme $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$, the composed scheme $\Pi_{\text{AE}}$ satisfies the security notion of Authenticated Encryption (typically IND-CPA + INT-CTXT). A generic proof treats $\Pi_E$ and $\Pi_M$ as black-box oracles that satisfy their respective definitions, without relying on internal structural properties of the concrete algorithms.

### Demonstration that E&M Fails Generic Security
To prove that Encrypt-and-MAC (E&M) is not generically secure, it suffices to construct a counterexample: a specific IND-CPA secure encryption scheme $\Pi_E$ and a specific EUF-CMA secure MAC scheme $\Pi_M$ such that the E&M composition $\Pi_{\text{E\&M}}$ is *not* IND-CPA secure. If generic security held, the composition would remain secure for *all* secure instantiations.

**Counterexample Construction:**
1. Let $\Pi_E$ be any standard IND-CPA secure encryption scheme (e.g., CTR mode with a random IV and a pseudorandom generator).
2. Let $\Pi_{\text{base}} = (\text{Gen}_{\text{base}}, \text{Tag}_{\text{base}}, \text{Vfy}_{\text{base}})$ be a fixed-length EUF-CMA secure MAC (e.g., CBC-MAC with domain separation, or a PRF-based MAC like HMAC instantiated with a secure PRF).
3. Define a new MAC scheme $\Pi_M = (\text{Gen}_M, \text{Tag}^*, \text{Vfy}^*)$ as follows:
   - $\text{Gen}_M(1^\lambda)$ runs $\text{Gen}_{\text{base}}(1^\lambda)$ to obtain key $K$.
   - For a message $M \in \{0,1\}^n$, let $b_M$ denote the first bit of $M$. Define $\text{Tag}^*_K(M) \coloneqq \text{Tag}_{\text{base}}(K, M) \parallel b_M$.
   - $\text{Vfy}^*_K(M, (T, b))$ outputs $1$ if and only if $b = b_M$ and $\text{Vfy}_{\text{base}}(K, M, T) = 1$.

**Proof that $\Pi_M$ is EUF-CMA Secure:**
Suppose an efficient adversary $\mathcal{A}^*$ forges a valid tag for $\Pi_M$ with non-negligible probability. Upon receiving a forgery $(M^*, (T^*, b^*))$, the adversary can construct a forger $\mathcal{A}_{\text{base}}$ for $\Pi_{\text{base}}$ by outputting $(M^*, T^*)$. Since $\text{Vfy}^*$ requires $T^* = \text{Tag}_{\text{base}}(K, M^*)$ for the tag to be valid, any successful forgery for $\Pi_M$ directly yields a successful forgery for $\Pi_{\text{base}}$. The appended bit $b^*$ provides no computational assistance in generating the secure MAC component $T^*$. Therefore, $\text{Adv}_{\text{EUF-CMA}}^{\Pi_M}(\mathcal{A}^*) \leq \text{Adv}_{\text{EUF-CMA}}^{\Pi_{\text{base}}}(\mathcal{A}_{\text{base}})$, which is negligible by assumption. Hence, $\Pi_M$ is EUF-CMA secure.

**Attack Breaking IND-CPA of $\Pi_{\text{E\&M}}$:**
The E&M scheme produces ciphertexts as $(C, T) \coloneqq (\text{Enc}_E(K_E, M), \text{Tag}^*_K(M))$. We now describe a PPT adversary $\mathcal{A}$ against the IND-CPA security of $\Pi_{\text{E\&M}}$:
1. $\mathcal{A}$ chooses two distinct messages $M_0, M_1 \in \{0,1\}^n$ such that their first bits differ (e.g., $M_0 = 0\|0\|\dots$ and $M_1 = 1\|1\|\dots$).
2. $\mathcal{A}$ submits $M_0, M_1$ to the IND-CPA challenger and receives a challenge ciphertext $(C^*, T^*)$.
3. $\mathcal{A}$ parses $T^*$ as $(T_{\text{base}}^*, b^*)$ and inspects the appended bit $b^*$.
4. If $b^* = 0$, $\mathcal{A}$ outputs $0$; otherwise, it outputs $1$.

Since $\text{Tag}^*_K(M^*) = \text{Tag}_{\text{base}}(K, M^*) \parallel \text{first\_bit}(M^*)$, the bit $b^*$ in the challenge tag is exactly $\text{first\_bit}(M^*)$. The encryption $C^*$ may leak nothing, but the tag perfectly reveals which message was encrypted. Thus, $\mathcal{A}$ distinguishes the challenge with probability $1$, achieving an IND-CPA advantage of $\frac{1}{2}$ (or advantage $1$ in the standard bit-flip formulation). This violates the IND-CPA requirement for an AE scheme.

**Conclusion:**
We have constructed a valid IND-CPA secure encryption scheme and a valid EUF-CMA secure MAC scheme whose E&M composition completely leaks a bit of the plaintext via the MAC tag. Because the security of the composition fails for these legitimate building blocks, and because no black-box reduction can mitigate the inherent plaintext leakage caused by computing a MAC directly on $M$, E&M does not achieve generic security.