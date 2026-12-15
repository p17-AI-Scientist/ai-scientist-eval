# Answer to Problem 3 (B)

## IND‑CCA Security Game for a Public‑Key Encryption Scheme

Let 
\(\Pi = (\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption (PKE) scheme.
The standard *indistinguishability under adaptive chosen‑ciphertext attack* (IND‑CCA) notion is defined by the following probabilistic experiment between a **challenger** \(\mathcal{C}\) and an **adversary** \(\mathcal{A}\).

---
### Game description
1. **Setup**
   - The challenger runs \( (\mathsf{pk},\mathsf{sk}) \leftarrow \mathsf{KGen}(1^{\lambda}) \) and gives the public key \(\mathsf{pk}\) to the adversary.
2. **Decryption‑oracle phase (pre‑challenge)**
   - The adversary may adaptively query a *decryption oracle* \(\mathcal{O}_{\mathsf{dec}}^{\mathsf{sk}}\) up to a total of \(q_{d}\) times.  For a query ciphertext \(c\), the oracle returns \(\mathsf{Dec}_{\mathsf{sk}}(c)\).  The adversary may not submit the special symbol \(\bot\) as a query (or any malformed ciphertext) – any such query is answered with \(\bot\).
3. **Challenge**
   - The adversary outputs two equal‑length messages \(m_{0}, m_{1} \in \mathcal{M}\).
   - The challenger picks a random bit \(b \leftarrow \{0,1\}\) and computes the challenge ciphertext \(c^{*} \leftarrow \mathsf{Enc}_{\mathsf{pk}}(m_{b})\).  The ciphertext \(c^{*}\) is sent to \(\mathcal{A}\).
4. **Decryption‑oracle phase (post‑challenge)**
   - The adversary continues to make decryption‑oracle queries, still respecting the overall limit of \(q_{d}\) queries, **with the additional restriction** that it is never allowed to query the exact challenge ciphertext \(c^{*}\).  If it does, the oracle returns \(\bot\).
5. **Guess**
   - Finally, the adversary outputs a bit \(b'\).  Its *advantage* in the game is defined as
   \[ \text{Adv}^{\text{IND‑CCA}}_{\Pi,\mathcal{A}}(\lambda) = \big|\Pr[b' = b] - 1/2\big|. \]
---
### \((q_{d}, t, \epsilon)\)-security
A scheme \(\Pi\) is said to be **\((q_{d}, t, \epsilon)\)-IND‑CCA‑secure** if for every probabilistic polynomial‑time adversary \(\mathcal{A}\) that:
* runs in time at most \(t\) (measured in elementary operations on a RAM model),
* makes at most \(q_{d}\) decryption‑oracle queries (including both phases),

the following holds:
\[ \text{Adv}^{\text{IND‑CCA}}_{\Pi,\mathcal{A}}(\lambda) \le \epsilon(\lambda) \]
for all sufficiently large security parameters \(\lambda\).  In other words, no efficient adversary that is limited to \(q_{d}\) decryption queries can distinguish which of the two challenge messages was encrypted with probability noticeably better than random guessing, except with advantage at most \(\epsilon\).

---
## Why IND‑CCA is important in practice
1. **Resistance to adaptive attacks** – In real deployments an attacker may obtain ciphertexts (e.g., intercepted network traffic) and may also be able to obtain *partial* decryptions (for instance via a corrupted server, side‑channel leakage, or a padding‑oracle).  IND‑CCA models exactly this capability by granting the adversary a decryption oracle both before and after seeing the challenge ciphertext.
2. **Prevents malleability‑based exploits** – Schemes that are only IND‑CPA secure (chosen‑plaintext) can be *malleable*: an adversary can modify a ciphertext into a related one and learn something about the underlying plaintext after decryption.  IND‑CCA security rules out such attacks because any useful manipulation would have to be detected via the decryption oracle, which the definition disallows for the challenge ciphertext.
3. **Foundation for higher‑level protocols** – Many protocols (e.g., hybrid encryption, key‑exchange, sign‑then‑encrypt) rely on the underlying encryption primitive being IND‑CCA secure.  If the primitive were weaker, the protocol could inherit attacks such as *ciphertext substitution*, *chosen‑ciphertext replay*, or *plaintext recovery*.
4. **Real‑world standards** – Modern standards (e.g., RSA‑OAEP, RSA‑PSS, ElGamal with appropriate padding, CCA‑secure KEMs such as Fujisaki‑Okamoto) explicitly require IND‑CCA security.  Deployments that ignore this requirement have historically been broken (e.g., the Bleichenbacher attack on naïve RSA PKCS#1 v1.5).

Hence, IND‑CCA provides a strong and realistic guarantee: even an adversary with decryption capabilities cannot learn any information about the encrypted message beyond what is already publicly known.  This makes the encryption scheme safe to use in hostile environments where attackers may interact with the decryption functionality.

---
**Summary**
* The IND‑CCA game gives the adversary a decryption oracle, forbids querying the challenge ciphertext, and measures the advantage of guessing the encrypted bit.
* A scheme is \((q_{d}, t, \epsilon)\)-secure if any adversary limited to \(q_{d}\) oracle queries and time \(t\) has advantage at most \(\epsilon\).
* Satisfying IND‑CCA is essential because it models the strongest realistic attack model for public‑key encryption and prevents practical attacks that arise from malleability or oracle access.
