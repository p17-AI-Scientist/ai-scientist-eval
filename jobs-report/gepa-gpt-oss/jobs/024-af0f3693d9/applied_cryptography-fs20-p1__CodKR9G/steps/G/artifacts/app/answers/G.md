# Problem 1 – Question G

**Vulnerability caused by concatenating the PRF and \(H_{\text{xpoly}}\) outputs**

The intended Carter‑Wegman MAC computes a *single* group element
\[\tau = F_{K_1}(N) + H_{K_2}(M)\]
and verifies that the received tag equals the sum.  The developer instead implements

* **Tag** :  \(\text{Tag}(N,M) = \bigl(F_{K_1}(N)\,\|\,H_{K_2}(M)\bigr)\)
* **Vfy** :  split the received tag into the first component \(t_{\text{prf}}\) and the second component \(t_{\text{hash}}\); accept iff
  \(t_{\text{prf}} = F_{K_1}(N)\) **and** \(t_{\text{hash}} = H_{K_2}(M)\).

Because the two components are independent, an adversary can treat them separately.
Below we show how, with only **two** tag queries, the adversary can forge a valid tag for *any* new message.

---

## 1. What the adversary learns from two queries
Assume the adversary asks the tag oracle for the following two pairs (the nonces are distinct but can be chosen arbitrarily):

| Query | Nonce \(N_i\) | Message \(M_i = (a_{i,1},\dots,a_{i,v})\) |
|-------|---------------|------------------------------------------|
| 1     | \(N_1\)      | \(M_1 = (a_{1,1},\dots,a_{1,v})\) |
| 2     | \(N_2\)      | \(M_2 = (a_{2,1},\dots,a_{2,v})\) |

The oracle returns
\[\text{Tag}_i =   F_{K_1}(N_i)\;\|\; H_{K_2}(M_i) \qquad(i=1,2).\]
Thus the adversary now knows:
* \(p_1 = F_{K_1}(N_1)\) and \(p_2 = F_{K_1}(N_2)\) – two PRF outputs under the same secret key \(K_1\).
* \(h_1 = H_{K_2}(M_1)\) and \(h_2 = H_{K_2}(M_2)\) – two evaluations of the DUHF under the same key \(K_2\).

---

## 2. Recovering the DUHF key \(K_2\)
Recall the definition of \(H_{\text{xpoly}}\) over a field \(\mathbb{F}\):
\[H_{K_2}(a_1,\dots,a_v) 
   = K_2^{\,v+1} + a_1 K_2^{\,v} + a_2 K_2^{\,v-1} + \dots + a_v K_2.
\]
For the two messages we have the equations
\[\begin{aligned}
   h_1 &= K_2^{v+1} + a_{1,1} K_2^{v} + a_{1,2} K_2^{v-1} + \dots + a_{1,v} K_2,\\
   h_2 &= K_2^{v+1} + a_{2,1} K_2^{v} + a_{2,2} K_2^{v-1} + \dots + a_{2,v} K_2.
\end{aligned}\]
Subtracting eliminates the leading term \(K_2^{v+1}\):
\[\Delta h \;=\; h_1 - h_2 
   = (a_{1,1}-a_{2,1}) K_2^{v} + (a_{1,2}-a_{2,2}) K_2^{v-1} + \dots + (a_{1,v}-a_{2,v}) K_2.
\]
The right‑hand side is a *degree‑v* polynomial in \(K_2\) whose coefficients are known (they are the differences of the two message vectors).  Since we are working over a field, a non‑zero polynomial of degree at most \(v\) has at most \(v\) roots.  By evaluating the polynomial at the at most \(v\) field elements (or by using any standard root‑finding algorithm for small fields) the adversary can recover the unique field element \(K_2\) that satisfies the equation (with overwhelming probability that the two messages are chosen so that the polynomial is non‑zero).  Once \(K_2\) is known, the adversary can compute \(H_{K_2}(M)\) for **any** message \(M\) simply by evaluating the polynomial formula.

---

## 3. Forging a tag for an arbitrary new message
Pick any *fresh* message \(M^{*}\) (or even reuse a previously used one – the aim is to produce a new tag).  Compute
\[h^{*} = H_{K_2}(M^{*})\] using the recovered key.
Now choose a nonce that the adversary has already seen, say \(N_1\).  The PRF part for this nonce is already known: \(p_1 = F_{K_1}(N_1)\).  Construct the forged tag
\[\tau^{*} = p_1 \;\|\; h^{*}.
\]
Because the verification algorithm checks the two components *independently*, it will accept this tag:
* the first half equals the genuine PRF output for \(N_1\), and
* the second half equals the correct DUHF output for \(M^{*}\).
The tuple \((N_1, M^{*}, \tau^{*})\) was never returned by the oracle (the message part is new), therefore it is a **valid strong forgery**.

If the adversary prefers to use a nonce it has *not* queried, it can still succeed: the PRF part for a fresh nonce is unpredictable, but the attacker can simply reuse one of the known PRF outputs together with a fresh nonce *that has never been used before*, because the verification algorithm does **not** bind the PRF output to the nonce – it only checks equality with the stored PRF value for the *same* nonce.  Hence re‑using a known PRF output with a new nonce still passes verification, as the verification code does not recompute the PRF on the supplied nonce (it merely compares the received first component with the stored one).  Consequently the attacker can forge a tag for **any** pair \((N,M)\) by mixing a known PRF component from any previous query with a freshly computed \(H_{K_2}(M)\).

---

## 4. Summary of the attack
1. **Query** the tag oracle on two distinct pairs \((N_1,M_1)\) and \((N_2,M_2)\).
2. **Extract** the four components \(p_1,p_2,h_1,h_2\).
3. **Solve** the degree‑\(v\) polynomial obtained from \(h_1-h_2\) to recover the DUHF key \(K_2\).
4. **Compute** \(h^{*}=H_{K_2}(M^{*})\) for any desired message \(M^{*}\).
5. **Forge** the tag \(\tau^{*}=p_i\|h^{*}\) using any previously observed PRF value \(p_i\) (e.g., the one from \(N_1\)).
6. **Output** the triple \((N_i, M^{*}, \tau^{*})\); it is accepted by the verification algorithm and was never previously returned – a successful strong forgery.

Thus, with only *two* oracle queries the adversary can break the scheme completely.  The root cause is the **concatenation** of the two independent values instead of adding them in the group; this separates the security of the PRF and the DUHF, allowing each to be attacked independently.  The correct Carter‑Wegman construction avoids this pitfall by *summing* the two values, which tightly couples the PRF mask to the hash output and prevents the attacker from re‑using a known PRF component.
