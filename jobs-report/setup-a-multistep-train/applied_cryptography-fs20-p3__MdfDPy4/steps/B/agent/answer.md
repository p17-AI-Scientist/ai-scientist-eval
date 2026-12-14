# Problem 3 – Question B  

## IND‑CCA Security (Indistinguishability under Adaptive Chosen‑Ciphertext Attack)

### 1.  Formal security game  

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption scheme with public‑key space \(\mathcal{PK}\), secret‑key space \(\mathcal{SK}\), message space \(\mathcal{M}\) and ciphertext space \(\mathcal{C}\).  
The **IND‑CCA game** is a two‑party interaction between a challenger \(\mathcal{C}\) and an adversary \(\mathcal{A}\).  The game proceeds in four phases:

| Phase | Description |
|-------|-------------|
| **Setup** | \(\mathcal{C}\) runs \((\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{KGen}(1^{\lambda})\) and gives \(\mathsf{pk}\) to \(\mathcal{A}\). |
| **Decryption‑oracle queries (pre‑challenge)** | \(\mathcal{A}\) may adaptively query a *decryption oracle* \(\mathcal{O}^{\mathsf{Dec}}_{\mathsf{sk}}\) on any ciphertext \(c\in\mathcal{C}\).  The challenger returns \(\mathsf{Dec}_{\mathsf{sk}}(c)\).  The total number of such queries is limited to at most \(q_{d}\) (see §2). |
| **Challenge** | \(\mathcal{A}\) outputs two *equal‑length* messages \(m_{0},m_{1}\in\mathcal{M}\).  The challenger samples a uniform random bit \(b\in\{0,1\}\) and computes the challenge ciphertext \(c^{*}\leftarrow\mathsf{Enc}_{\mathsf{pk}}(m_{b})\).  The value \(c^{*}\) is sent to \(\mathcal{A}\). |
| **Decryption‑oracle queries (post‑challenge)** | \(\mathcal{A}\) continues to make adaptive decryption‑oracle queries, **with the restriction** that it may never query the exact challenge ciphertext \(c^{*}\).  Again the total number of queries (including the pre‑challenge ones) is bounded by \(q_{d}\). |
| **Guess** | Finally, \(\mathcal{A}\) outputs a bit \(\hat b\in\{0,1\}\). |

The adversary **wins** the game if \(\hat b = b\).  Its **advantage** in the IND‑CCA experiment is

\[
\operatorname{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi}(\mathcal{A})
 \;:=\;
\bigl| \Pr[\hat b = b] - 1/2 \bigr|,
\]

where the probability is over the randomness of \(\mathsf{KGen}\), the encryption of the challenge ciphertext, the random bits used by \(\mathcal{A}\), and any internal randomness of the decryption oracle.

The game captures **adaptive** chosen‑ciphertext attacks because the adversary may interleave encryption‑oracle (the challenge) and decryption‑oracle queries arbitrarily, except for the trivial query of the challenge ciphertext itself.

---

### 2.  \((q_{d},t,\epsilon)\)-IND‑CCA security  

Fix a security parameter \(\lambda\).  A PKE scheme \(\Pi\) is said to be **\((q_{d},t,\epsilon)\)‑secure** (or \((q_{d},t,\epsilon)\)‑IND‑CCA secure) if **every** probabilistic polynomial‑time adversary \(\mathcal{A}\) that

* runs for at most \(t\) time steps (including the time spent on oracle calls), and  
* makes at most \(q_{d}\) total decryption‑oracle queries (pre‑ and post‑challenge combined),

satisfies  

\[
\operatorname{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi}(\mathcal{A}) \le \epsilon .
\]

In words: **no efficient adversary that is allowed at most \(q_{d}\) decryption queries can distinguish which of the two challenge messages was encrypted with probability better than \(1/2+\epsilon\).**  

When we speak of “the scheme is IND‑CCA secure”, we implicitly mean that there exists a *negligible* function \(\operatorname{negl}(\lambda)\) such that for every polynomial \(p(\cdot)\) there is a polynomial \(q(\cdot)\) with the property that for all sufficiently large \(\lambda\),

\[
\text{any PPT adversary with } q_{d}\le p(\lambda),\; t\le q(\lambda)
\text{ satisfies } \operatorname{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi}(\mathcal{A})\le \operatorname{negl}(\lambda).
\]

Thus the triple \((q_{d},t,\epsilon)\) is a concrete way of quantifying the bound for a *specific* class of adversaries; the usual asymptotic definition replaces \(\epsilon\) by a negligible function and lets \(q_{d},t\) be any polynomial in \(\lambda\).

---

### 3.  Why IND‑CCA is the right notion for practical public‑key encryption  

| Practical scenario | Threat model captured by IND‑CCA |
|--------------------|---------------------------------|
| **Man‑in‑the‑middle / active network attacker** who can intercept ciphertexts, modify them, and submit the modified versions to a legitimate decryption device (e.g., a TLS server). | The attacker is modelled exactly as an IND‑CCA adversary: it obtains ciphertexts of interest (the challenge) and can query the decryption oracle on any *other* ciphertext, mimicking the ability to provoke the decryption device to process attacker‑controlled ciphertexts. |
| **Padding‑oracle attacks** (e.g., the classic Bleichenbacher attack on RSAPKCS#1 v1.5). | These attacks exploit the fact that the decryption algorithm leaks *any* information about the plaintext of a malformed ciphertext.  IND‑CCA security forbids any such leakage: a successful decryption‑oracle query must not give the adversary an advantage in distinguishing the encrypted message. |
| **Hybrid encryption** (KEM‑DEM) where the public‑key component encrypts a random session key that is then used for symmetric encryption. | The security of the whole hybrid construction reduces to the IND‑CCA security of the KEM; if the KEM were only IND‑CPA secure, the adversary could manipulate the ciphertext and learn information about the session key, breaking confidentiality of the subsequent symmetric ciphertexts. |
| **Key‑re‑use and forward secrecy** – a long‑lived public key may encrypt many independent sessions. | IND‑CCA guarantees that even after seeing arbitrarily many ciphertexts (and being able to decrypt any of them except the one under test), the adversary learns nothing about the *specific* plaintext of the challenge ciphertext. This property is essential for composability in protocols. |

In short, **IND‑CCA is the strongest standard confidentiality notion for public‑key encryption that is still achievable for well‑designed schemes** (e.g., RSA‑OAEP, Cramer–Shoup, ElGamal with a proof system, ...).  If a scheme fails IND‑CCA, an active attacker can potentially recover plaintexts or forge ciphertexts that will be accepted as valid, leading to catastrophic breaches such as key extraction, message forgery, or complete protocol breakage.  Consequently, modern standards (e.g., PKCS #1 v2.2, NIST SP 800‑56B, TLS 1.3) require public‑key encryption primitives to satisfy IND‑CCA security.

---  

**Conclusion**  
The IND‑CCA game precisely captures an adversary’s ability to adaptively query a decryption oracle both before and after seeing a challenge ciphertext, while being forbidden from simply asking for the decryption of the challenge itself.  A scheme that is \((q_{d},t,\epsilon)\)‑IND‑CCA secure limits any feasible adversary’s advantage to at most \(\epsilon\), and when \(\epsilon\) is negligible the scheme is considered secure in practice.  This security level is essential because it models realistic active attacks on public‑key encryption and underpins the confidentiality guarantees of higher‑level protocols that rely on public‑key primitives.
