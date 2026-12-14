**File:** `/app/answers/F.md`  

---  

# Problem 1 – F  
### High‑level security argument for the Carter‑Wegman nonce‑based MAC  

The MAC is defined as  

\[
\text{Tag}_{K_1,K_2}(N,M)=F(K_1,N)\;+\;H(K_2,M),
\]

* \(F : \mathcal{K}_1\times\mathcal{N}\rightarrow\mathcal{T}\) is a PRF,  
* \(H : \mathcal{K}_2\times\mathcal{M}\rightarrow\mathcal{T}\) is an \(\epsilon\)-DUHF,  
* “\(+\)” and “\(-\)” are the group operation on \(\mathcal{T}\).

The adversary receives a Tag‑oracle that, on a fresh nonce \(N\) and a chosen message \(M\), returns the above sum.  
To win (strong‑unforgeability) the adversary must output a triple \((N^{*},M^{*},T^{*})\) such that  

\[
T^{*}=F(K_1,N^{*})+H(K_2,M^{*})
\]

and \((N^{*},M^{*},T^{*})\) was never returned by the oracle.

We analyse the two mutually exclusive possibilities for the forged nonce.

---

## Case (i) – New nonce (never queried)

*The adversary has never seen the PRF value \(F(K_1,N^{*})\).*

1. **PRF view.**  
   For a fixed key \(K_1\), the function \(N\mapsto F(K_1,N)\) is computationally indistinguishable from a random function \(R:\mathcal{N}\rightarrow\mathcal{T}\).  
   Therefore, conditioned on the adversary’s view of all previous tags, the value \(F(K_1,N^{*})\) is essentially an independent, uniformly random element of \(\mathcal{T}\).

2. **What the adversary knows.**  
   The term \(H(K_2,M^{*})\) is a deterministic value that depends on the secret key \(K_2\) and the message \(M^{*}\).  
   Since \(K_2\) is unknown, the adversary has no information about this term; the only way to obtain the correct tag is to guess the **sum** of a uniform random group element (the PRF output) and an unknown fixed element (the DUHF output).

3. **Success probability.**  
   The probability of guessing the correct sum is exactly the probability of guessing the random PRF output, i.e.  

   \[
   \Pr[\text{forge\;in\;this\;case}]
   \le \frac{1}{|\mathcal{T}|} \;+\; \operatorname{Adv}^{\text{PRF}}_{F}(B),
   \]

   where the first term is the information‑theoretic bound and the second term accounts for the (negligible) advantage of any PRF distinguisher \(B\).

Thus, for a fresh nonce the security of the MAC reduces to the PRF security; the DUHF plays no role because its output is simply added to a fresh random mask.

---

## Case (ii) – Re‑used nonce (nonce appeared in a Tag‑oracle query)

Assume the adversary previously queried the oracle on the same nonce \(N\) with some message \(M_{0}\) and obtained  

\[
T_{0}=F(K_1,N)+H(K_2,M_{0}).
\]

To forge a new pair \((N,M^{*},T^{*})\) the adversary must output a tag satisfying  

\[
T^{*}=F(K_1,N)+H(K_2,M^{*}).
\]

Since the term \(F(K_1,N)\) is already known (it is exactly the same value that was used to produce \(T_{0}\)), the only unknown quantity is the **difference**  

\[
\Delta \;=\; H(K_2,M^{*})-H(K_2,M_{0}).
\]

Consequently the adversary can compute a candidate tag as  

\[
\tilde{T}=T_{0}+\Delta .
\]

The adversary’s task reduces to **guessing the correct group‑difference \(\Delta\)**.  
The \(\epsilon\)-DUHF property guarantees that for any two distinct messages \(m_{1}\neq m_{2}\) and any target value \(\delta\in\mathcal{T}\),

\[
\Pr_{K_2}[\,H(K_2,m_{1})-H(K_2,m_{2}) = \delta\,] \;\le\; \epsilon .
\]

Thus, even after seeing \(H(K_2,M_{0})\) (embedded in \(T_{0}\)), the probability that the adversary correctly predicts the difference to any new message \(M^{*}\) is bounded by \(\epsilon\).  

Formally,

\[
\Pr[\text{forge\;in\;this\;case}]
   \le \epsilon \;+\; \operatorname{Adv}^{\text{PRF}}_{F}(B),
\]

where the PRF advantage appears only because the reduction must also rule out the (negligible) possibility that the adversary distinguishes the PRF from random and thereby obtains extra information about \(F(K_1,N)\).

---

## Putting the two cases together

Let \(q\) be the number of Tag‑oracle queries. The overall forging advantage of any PPT adversary \(\mathcal{A}\) is bounded by the sum of the two case‑specific bounds:

\[
\operatorname{Adv}^{\text{SUF-CMA}}_{\text{C‑W MAC}}(\mathcal{A})
   \;\le\;
   \operatorname{Adv}^{\text{PRF}}_{F}(B)
   \;+\; \frac{1}{|\mathcal{T}|}
   \;+\; \epsilon .
\]

All three terms are negligible for a secure PRF, a large tag space, and a small \(\epsilon\).  
Hence the Carter‑Wegman construction yields a **strongly unforgeable nonce‑based MAC**:  

*If the forged nonce is new, the attacker must guess a fresh PRF output (hard by PRF security).*  
*If the forged nonce has been used before, the attacker must predict a DUHF output difference (hard by the \(\epsilon\)-DUHF property).*  

Therefore, under the PRF and \(\epsilon\)-DUHF assumptions, the MAC is secure. ∎
