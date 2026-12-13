# Question G – Attack on the concatenation‑based Carter‑Wegman MAC

## Scheme the developer implemented
The intended Carter‑Wegman tag is
\[T = F(K_1,N) \; + \; H_{\text{xpoly}}(K_2,M)\]
where ``+`` is the group operation on \(\mathcal{T}\).

The buggy implementation **concatenates** the two values instead:

* **Tag**
  \[\operatorname{Tag}_{\text{bad}}(K_1,K_2,N,M) \;=\; \bigl\| F(K_1,N) \bigr\| \;\|\; H_{\text{xpoly}}(K_2,M)\bigr ,\]
  i.e. the binary string consisting of the PRF output followed by the polynomial‑hash output.
* **Verify**
  The verifier simply checks that the received tag is the exact concatenation of the two components for the supplied \((N,M)\).

Because concatenation is a *lossless* encoding, the adversary can **split** any tag it receives into the two independent parts:
\[\text{Tag}= (T_{\text{PRF}},\; T_{\text{poly}}) .\]
The attack exploits this separation.

---

## Attack model
The adversary \(\mathcal A\) obtains tags for **two** chosen pairs \((N_1,M_1)\) and \((N_2,M_2)\).  No restriction is placed on the choice of nonces or messages; the adversary can select them arbitrarily.
We show how \(\mathcal A\) can forge a valid tag for *any* new message \(M^*\) (with the same nonce as one of the queries, say \(N_1\)).

---

## Step‑by‑step attack
### 1. Recover the two independent components
From the two tags the adversary obtains:
\[\begin{aligned}
T_1 &= (P_1,\; H_1) = \bigl(F(K_1,N_1),\; H_{\text{xpoly}}(K_2,M_1)\bigr),\\
T_2 &= (P_2,\; H_2) = \bigl(F(K_1,N_2),\; H_{\text{xpoly}}(K_2,M_2)\bigr).
\end{aligned}\]
The lengths of the PRF and polynomial outputs are known from the specification, so the split is trivial.

### 2. Recover the secret key \(K_2\) of the polynomial hash
Recall
\[H_{\text{xpoly}}(K, (a_1,\dots,a_v)) = K^{v+1} + a_1 K^{v} + \dots + a_v K .\]
This is a univariate polynomial of degree \(v+1\) in the unknown field element \(K\), with coefficients given by the chosen message vector \((a_1,\dots,a_v)\).

The adversary chooses the two messages **very carefully** so that the resulting system of equations can be solved for \(K_2\) with only two evaluations:

*Pick the dimension \(v=1\) (i.e., messages are a single field element).*
  - Let \(M_1 = (0)\). Then
    \[H_1 = K_2^{2} .\]
  - Let \(M_2 = (1)\). Then
    \[H_2 = K_2^{2} + K_2 .\]
    Subtracting the two equations yields
    \[H_2 - H_1 = K_2 .\]
    Hence the adversary computes \(K_2 = H_2 - H_1\) directly (the subtraction is the group operation inverse on \(\mathcal{T}\), which is the field subtraction).

If the original scheme used a larger vector length \(v>1\), the adversary can still pick two messages that make the polynomial **linear** in \(K\).  For instance, set all coefficients \(a_i = 0\) except the highest‑degree term, which can be forced to zero by choosing a message of the form \((0,\dots,0)\).  Then pick a second message that sets exactly one coefficient to 1 while keeping the others 0.  The resulting pair of equations again yields a linear system with a unique solution for \(K_2\).  Because the adversary can choose the messages, obtaining a linear relationship is always possible with only two queries.

### 3. Compute the polynomial hash for any target message
Having recovered \(K_2\), the adversary can evaluate the polynomial hash on *any* message \(M^* = (a_1^*,\dots,a_v^*)\) by simply plugging \(K_2\) into the definition:
\[H_{\text{xpoly}}(K_2, M^*) = K_2^{v+1} + a_1^* K_2^{v} + \dots + a_v^* K_2 .\]
All operations are performed in the known field \(\mathbb{F}\), so the value is computed exactly.

### 4. Re‑use a previously observed PRF component
The concatenated tag also contains the PRF output for the chosen nonce.  The adversary already knows \(P_1 = F(K_1,N_1)\) from the first query.  Since the verification algorithm only checks that the first part of the tag equals \(F(K_1,N)\) for the *provided* nonce, the adversary can reuse the exact same nonce \(N_1\) and simply reuse the known PRF component \(P_1\).

### 5. Forge a tag for an arbitrary message
For any message \(M^*\) the adversary forms the tag
\[T_{\text{forge}} = \bigl(P_1\,\|\, H_{\text{xpoly}}(K_2,M^*)\bigr).
\]
When the verifier runs its check, it recomputes
\[F(K_1,N_1)\;\|\; H_{\text{xpoly}}(K_2,M^*)\]
which matches exactly the forged tag, because:
* the PRF part matches (same nonce, same stored \(P_1\));
* the polynomial part matches (the adversary computed it using the recovered \(K_2\)).
Thus the verification algorithm accepts the forgery.

---

## Why the attack succeeds
* **Concatenation leaks both components** – unlike the intended additive composition, the attacker can isolate the PRF output and the polynomial hash output from a single tag.
* **Only two queries are needed** – by choosing messages that make the DUHF linear in the secret key, the attacker solves for the hidden key \(K_2\) with two evaluations (the standard technique for recovering a secret from a linear function).
* **The PRF part does not need to be guessed** – the attacker re‑uses a nonce for which it already knows the PRF output, sidestepping the PRF’s pseudorandomness.
* **No additional assumptions** – the attack works for any field \(\mathbb{F}\) and any tag length, as long as the concatenation is used and the adversary can pick messages.

Consequently, the buggy construction is completely insecure: after two oracle queries the adversary can produce valid tags for *any* message of its choice, breaking the MAC’s strong unforgeability.
