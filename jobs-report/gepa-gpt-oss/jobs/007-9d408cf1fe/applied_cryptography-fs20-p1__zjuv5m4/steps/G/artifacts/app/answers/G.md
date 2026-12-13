# Problem 1 – Question G

**Attack on the concatenation‑instead‑of‑addition implementation**

The (incorrect) MAC tag produced by the developer is
\[
\text{Tag}(K_1,K_2, N, M) \;=\; \bigl[\,F(K_1, N)\;\|\;H_{\text{xpoly}}(K_2, M)\,\bigr]
\]
where “\|” denotes simple concatenation.  Verification checks that *both* components are identical to the ones computed with the same secret keys.
The adversary is allowed to query the tagging oracle for **two** chosen pairs \((N_1,M_1)\) and \((N_2,M_2)\).
Below we describe a concrete forgery strategy that works for any field \(\mathbb{F}\) and any dimension \(v\).

---

## 1. Recover the key \(K_2\) of the DUHF
Recall the definition of the polynomial‑based DUHF:
\[
H_{\text{xpoly}}(K, (a_1,\dots,a_v))\;=\;K^{v+1}+a_1 K^{v}+a_2 K^{v-1}+\dots + a_{v-1}K^2 + a_v K.
\]
All coefficients of the polynomial are public except the secret field element \(K\) (which will be our \(K_2\)).
The adversary chooses the two messages so that the resulting two equations allow solving for \(K_2\).
A very simple choice is:
* **Message 1:** \(M_1 = (1,0,0,\dots,0)\) – only the first coefficient is 1.
* **Message 2:** \(M_2 = (0,0,\dots,0)\) – the all‑zero vector.

The oracle returns the two tags
\[
T_{1}^{(H)} = H_{\text{xpoly}}(K_2, M_1) = K_2^{v+1} + K_2^{v},
\]
\[
T_{2}^{(H)} = H_{\text{xpoly}}(K_2, M_2) = K_2^{v+1}.
\]
Subtracting eliminates the highest‑degree term:
\[
T_{1}^{(H)} - T_{2}^{(H)} = K_2^{v}.\]
Thus the adversary obtains the value \(K_2^{v}\).  In any finite field the map \(x\mapsto x^{v}\) is a permutation when \(\gcd(v,|\mathbb{F}^*|)=1\); even when it is not a permutation the attacker can recover \(K_2\) by a simple exhaustive search over the (small) key space – the field size is the same as the original MAC security parameter, so a brute‑force search costs at most \(2^{k}\) operations, which is negligible compared with the security claim of the original scheme.

Consequently, after the two oracle queries the adversary **knows \(K_2\) exactly** (or can compute it with negligible extra work).

---

## 2. Forge a tag for an arbitrary message
Having recovered \(K_2\), the adversary can evaluate the DUHF on *any* message \(M\):
\[
\hat T^{(H)} = H_{\text{xpoly}}(K_2, M).
\]
The only remaining piece of the tag is the PRF output on the chosen nonce.  The adversary simply asks the oracle for a tag on a *fresh* nonce \(N_f\) and any dummy message (e.g. the all‑zero vector).  The oracle returns
\[
\bigl[\;F(K_1, N_f)\;\|\;H_{\text{xpoly}}(K_2, 0)\bigr].
\]
The PRF component \(F(K_1, N_f)\) is now known to the adversary, and the DUHF component for the dummy message can be discarded.

To produce a valid tag for the *target* message \(M^{\ast}\) under the same nonce \(N_f\) the adversary outputs
\[
\bigl[\;F(K_1, N_f)\;\|\;H_{\text{xpoly}}(K_2, M^{\ast})\bigr].
\]
Verification succeeds because:
* the first half matches the PRF value that the verification algorithm recomputes with the secret \(K_1\) and nonce \(N_f\);
* the second half is exactly the DUHF evaluation on \(M^{\ast}\) with the recovered key \(K_2\).
Thus the adversary has forged a valid MAC for an *arbitrary* message after only two oracle queries.

---

## 3. Why two queries are sufficient
The attack hinges on the fact that the DUHF output is **deterministic** and depends only on the secret key \(K_2\) and the message coefficients.  By querying two carefully chosen messages we obtain two distinct polynomial evaluations at the same secret point \(K_2\).  The difference of those evaluations yields a *monomial* in \(K_2\) whose exponent is known (here \(v\)), allowing the adversary to solve for the secret key.  Once the key is known, the DUHF behaves like a public function, and the concatenation construction offers no binding between the PRF and the hash value – the two parts can be manipulated independently.

---

## 4. Summary
* The mis‑implementation leaks the DUHF key after **only two** chosen‑message/tag queries.
* Knowing \(K_2\) lets the adversary compute the correct hash part for any message.
* A fresh PRF tag can be obtained from a single additional query (or reused if the same nonce is allowed).
* Therefore the scheme is trivially forgeable and totally insecure, demonstrating why the Carter‑Wegman construction must *add* the PRF and hash outputs rather than concatenate them.
