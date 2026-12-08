

# Question C: Generic Security and the Failure of E&M

## 1. Definition of Generic Security
In the context of constructing an Authenticated Encryption (AE) scheme from a symmetric encryption scheme $\Pi_E$ and a MAC scheme $\Pi_M$, **generic security** means that the security of the composed scheme can be proven *solely* using the standard security guarantees of the underlying components. 

Specifically, a composition is generically secure if, for **any** encryption scheme $\Pi_E$ that is IND-CPA secure and **any** MAC scheme $\Pi_M$ that is UF-CMA (or INT-CTXT) secure, the resulting composite AE scheme is secure (i.e., IND-CPA and INT-CTXT secure). A generic reduction implies that the proof of security for the AE scheme does not rely on any special internal properties of the encryption or MAC algorithms other than their standard definitions.

## 2. Demonstration that E&M is Not Generically Secure
To show that the Encrypt-and-MAC (E&M) composition is not generically secure, we construct an IND-CPA secure encryption scheme $\Pi_E$ and a UF-CMA secure MAC scheme $\Pi_M$ such that their E&M composition is insecure (specifically, it fails IND-CPA security).

### Step 1: Construct the Underlying Schemes
Let $\Pi_E = (\text{Gen}_E, \text{Enc}_E, \text{Dec}_E)$ be any standard IND-CPA secure encryption scheme, such as CTR mode built from a pseudorandom function. 

Let $\Pi_M = (\text{Gen}_M, \text{Tag}_M, \text{Vfy}_M)$ be any standard UF-CMA secure MAC scheme (e.g., HMAC).

We define a modified MAC scheme $\Pi_M' = (\text{Gen}_M, \text{Tag}_{M'}, \text{Vfy}_{M'})$ as follows:
*   **Key Generation:** $K_M \leftarrow \text{Gen}_M(1^\lambda)$.
*   **Tagging:** On input $m$, compute the standard tag $t \leftarrow \text{Tag}_M(m)$. Output the composite tag $T \leftarrow (t \parallel m[0])$, where $m[0]$ is the first bit of the message $m$.
*   **Verification:** On input $m$ and candidate tag $(t, b)$, compute $v \leftarrow \text{Vfy}_M(m, t)$. Return $1$ if $v=1$ and $b = m[0]$; otherwise return $0$.

### Step 2: Verify Security of the Components
*   **$\Pi_E$ is IND-CPA secure:** This holds by our initial assumption.
*   **$\Pi_M'$ is UF-CMA secure:** An adversary attempting to forge a tag $(t^*, b^*)$ for a new message $m^*$ must guess the first bit $m^*[0]$ correctly. Since the underlying $\text{Vfy}_M$ is secure, the probability of producing a valid $t^*$ without previously querying it is negligible. Appending $m[0]$ to the tag does not help an adversary forge a valid $t^*$, nor does it allow forging the bit $b^*$ independently. Therefore, $\text{Adv}_{\Pi_M'}^{\text{uf-cma}}(\mathcal{A}) \approx \text{Adv}_{\Pi_M}^{\text{uf-cma}}(\mathcal{A})$, which is negligible.

### Step 3: Demonstrate Insecurity of the E&M Composition
Consider the E&M composition of $\Pi_E$ and $\Pi_M'$. The encryption of a message $m$ under key $K = (K_E, K_M)$ is:
$$C \leftarrow (\text{Enc}_{K_E}(m), \text{Tag}_{M'}(m)) = (c, t \parallel m[0])$$

An IND-CPA adversary $\mathcal{A}$ for this E&M scheme can easily break its confidentiality:
1. $\mathcal{A}$ receives a challenge ciphertext $C^* = (c^*, t^* \parallel b^*)$ from the AE challenger, where $b^*$ is the first bit of the encrypted challenge message $m_\chi$ ($\chi \in \{0,1\}$).
2. $\mathcal{A}$ simply parses $C^*$ and reads the appended bit $b^*$.
3. $\mathcal{A}$ outputs $b^*$ as its guess for the encrypted message.

Since the tag $\text{Tag}_{M'}(m)$ explicitly reveals the first bit of $m$, the adversary wins the IND-CPA game with probability $1$. The adversary's advantage is:
$$\text{Adv}_{\Pi_{E\&M}}^{\text{ind-cpa}}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}$$
This advantage is non-negligible.

### Conclusion
Because we have demonstrated a secure encryption scheme $\Pi_E$ and a secure MAC scheme $\Pi_M'$ whose E&M composition fails IND-CPA security, we conclude that E&M is **not generically secure**. It requires additional non-generic assumptions (such as the MAC being a secure pseudorandom function or the encryption being a one-time pad) to ensure that the MAC tag does not leak information about the plaintext.