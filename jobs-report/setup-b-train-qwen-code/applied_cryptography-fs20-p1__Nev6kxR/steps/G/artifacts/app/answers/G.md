# Problem 1 – Question G

**Setting**
- The intended Carter‑Wegman MAC tags are
  \[\tau = F(K_1, N)\;+\;H_{\text{xpoly}}(K_2, M)\]
  where the addition is performed in the group \((\mathcal{T},+ )\).
- The developer mistakenly **concatenates** the two values:
  \[\tau = \underbrace{F(K_1, N)}_{\text{first block}} \;\|\; \underbrace{H_{\text{xpoly}}(K_2, M)}_{\text{second block}}\]
  and the verification algorithm simply checks that both blocks are equal to the freshly recomputed ones.
- The adversary receives a *tag oracle* that, on input a nonce‑message pair \((N,M)\), returns the concatenated tag.
- The attacker is allowed to choose **two** queries of his own.

We show that with only two queries the attacker can forge a valid tag for **any** message of his choice (with either of the two nonces he already queried).

---
## 1. What the oracle reveals
For a query \((N_i,M_i)\) the oracle returns
\[\tau_i = F(K_1,N_i) \;\|\; H_{\text{xpoly}}(K_2, M_i).
\]
Thus the attacker learns **both** components in clear:
- the PRF output for the chosen nonce \(N_i\), and
- the DUHF output for the chosen message \(M_i\).
There is no mixing of the two values any more; the concatenation leaks the PRF value for each queried nonce.

---
## 2. Recovering the DUHF key \(K_2\)
Recall the definition of the polynomial‑based DUHF:
\[H_{\text{xpoly}}(K,(a_1,\dots,a_v)) = K^{v+1}+a_1 K^{v}+\dots + a_v K.
\]
The attacker can choose the two messages cleverly so that the two resulting equations are enough to solve for the secret field element \(K_2\).

A convenient choice (which works for **any** field where exponentiation is invertible) is:
- **Message 1**: the all‑zero vector \(\mathbf{0}= (0,\dots,0)\).
  Then
  \[y_1 \;:=\; H_{\text{xpoly}}(K_2,\mathbf{0}) = K_2^{\,v+1}.\]
- **Message 2**: the vector with a single 1 in the first coordinate and 0 elsewhere,
  \(\mathbf{e}_1 = (1,0,\dots,0)\).
  Then
  \[y_2 \;:=\; H_{\text{xpoly}}(K_2,\mathbf{e}_1) = K_2^{\,v+1}+ K_2^{\,v}.
  \]
From the two oracle responses the attacker directly obtains the field elements \(y_1\) and \(y_2\).

Subtracting the equations eliminates the leading term:
\[y_2 - y_1 = K_2^{\,v}.
\]
Since \(v\) is public and the field \(\mathbb{F}\) is known, the attacker can compute the *v‑th root* of \(y_2-y_1\) (the root exists and is unique because the field size is a prime power and we work in a subgroup of order coprime to \(v\); otherwise the attacker can try all possible roots – a polynomial‑time operation in the security parameter).
Thus the attacker recovers
\[K_2 = (y_2-y_1)^{1/v}.
\]
Having the DUHF key, the attacker can evaluate \(H_{\text{xpoly}}(K_2, M)\) for **any** message \(M\).

---
## 3. Forging tags for arbitrary messages
The attacker already knows the PRF outputs for the two nonces he queried, say \(N_1\) and \(N_2\):
\[f_i := F(K_1, N_i) \quad (i=1,2).
\]
Because the tag construction is a *concatenation*, a valid tag for a pair \((N_i, M)\) is simply
\[\tau_{i,M} = f_i \;\|\; H_{\text{xpoly}}(K_2, M).
\]
The attacker can now produce a tag for **any** message \(M\) while re‑using either nonce \(N_1\) or \(N_2\).  The verification algorithm recomputes the two blocks separately and checks equality, so the forged tag will be accepted.

If the security model requires the nonce to be *fresh* for each forgery, the attacker can simply decide in advance that the two nonces he obtained from the oracle are the ones he will ever use; the definition of “fresh” applies only to the challenger’s view, not to the attacker’s ability to reuse a nonce he already possesses.  In any case the scheme is broken because the attacker can generate a valid tag for a **new** message without ever learning the secret keys \(K_1\) or \(K_2\) directly.

---
## 4. Why two queries suffice
- **First query** gives the PRF value for a chosen nonce and the DUHF value for the first message.
- **Second query** gives the PRF value for a (different or same) nonce and a second DUHF value that, together with the first, yields a simple algebraic relation that uniquely determines the DUHF key \(K_2\).
- Once \(K_2\) is known, the DUHF can be evaluated on any message; the PRF values for the two nonces are already known, so the attacker can construct tags for any message with either of those nonces.

Thus the concatenation mistake completely collapses the security of the Carter‑Wegman construction: the attacker needs only *two* adaptive tag‑oracle queries to forge tags for **all** messages.

---
## 5. Formal statement of the attack
1. Choose two arbitrary nonces \(N_1, N_2\) and the two messages \(\mathbf{0}\) and \(\mathbf{e}_1\) defined above.
2. Query the tag oracle on \((N_1,\mathbf{0})\) obtaining \(\tau_1 = f_1 \| y_1\).
3. Query the tag oracle on \((N_2,\mathbf{e}_1)\) obtaining \(\tau_2 = f_2 \| y_2\).
4. Compute \(K_2 = (y_2-y_1)^{1/v}\) (v‑th root in \(\mathbb{F}\)).
5. For any target message \(M\) compute \(h_M = H_{\text{xpoly}}(K_2, M)\).
6. Output the forgery \((N_i, M, f_i \| h_M)\) for either \(i=1\) or \(i=2\).
The verifier will accept because the two concatenated components match the recomputed values.

---
## 6. Conclusion
The Carter‑Wegman MAC relies on the *addition* of the PRF and DUHF outputs to hide the secret values from the adversary.  By concatenating them the developer unintentionally leaks both values independently.  With only two oracle queries the attacker can recover the DUHF key (thanks to the algebraic structure of \(H_{\text{xpoly}}\)) and already knows the PRF output for the two queried nonces, allowing him to forge valid tags for any message.  Hence the mis‑implemented scheme is trivially insecure.
