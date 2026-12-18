**Answer – Problem 3, Question B**  

---  

### 1. IND‑CCA security game  

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public‑key encryption (PKE) scheme.  
The standard IND‑CCA (indistinguishability under adaptive chosen‑ciphertext attack) experiment
\(\mathsf{Exp}^{\mathsf{ind\text{-}cca}}_{\mathcal{A}}(\Pi)\) is a game between a *challenger* \(\mathcal{C}\) and an
adversary \(\mathcal{A}\).  The game proceeds as follows.

1. **Key generation**  
   \[
   (pk,sk)\gets \mathsf{KGen}(1^{\lambda}) .
   \]  
   The public key \(pk\) is given to \(\mathcal{A}\); the secret key \(sk\) remains with \(\mathcal{C}\).

2. **Phase 1 – oracle access**  
   \(\mathcal{A}\) may adaptively query two oracles:  

   * **Encryption oracle** \(\mathsf{Enc}_{pk}(\cdot)\): on input a message \(m\) (any string of
     appropriate length) the challenger returns a ciphertext \(c\gets\mathsf{Enc}_{pk}(m)\).  

   * **Decryption oracle** \(\mathsf{Dec}_{sk}(\cdot)\): on input a ciphertext \(c\) the challenger
     returns \(m\gets\mathsf{Dec}_{sk}(c)\).  
   The only restriction is that \(\mathcal{A}\) must **not** query the decryption oracle on the
   *challenge ciphertext* that will be issued in Step 3 (the restriction is enforced by the
   challenger).

3. **Challenge**  
   \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1\).  
   The challenger flips a fair bit \(b\in\{0,1\}\) and computes the *challenge ciphertext*  

   \[
   c^{\*}\gets\mathsf{Enc}_{pk}(m_b) .
   \]  

   The challenger sends \(c^{\*}\) to \(\mathcal{A}\).

4. **Phase 2 – oracle access**  
   \(\mathcal{A}\) continues to have adaptive access to the same encryption oracle and to the
   decryption oracle, again **with the restriction** that it must never ask the decryption oracle
   on the exact ciphertext \(c^{\*}\) (or any ciphertext that is trivially related to it, e.g.
   a ciphertext that decrypts to the same plaintext; the exact formulation may be “the
   decryption oracle rejects \(c^{\*}\)”).  

5. **Guess**  
   Finally \(\mathcal{A}\) outputs a bit \(b'\).  

The **advantage** of \(\mathcal{A}\) in this experiment is  

\[
\mathsf{Adv}^{\mathsf{ind\text{-}cca}}_{\mathcal{A}}(\Pi)\;:=\;
\bigl|\Pr[b'=b]\;-\;\tfrac12\bigr|
\]

where the probability is taken over the random choices of the challenger (key generation,
the bit \(b\), and any randomness used by \(\mathsf{Enc}\) and \(\mathsf{Dec}\)) as well as any
internal randomness of \(\mathcal{A}\).

---

### 2. \((q_d, t, \epsilon)\)‑security definition  

Fix a security parameter \(\lambda\).  
A PKE scheme \(\Pi\) is **\((q_d, t, \epsilon)\)-IND‑CCA secure** if the following holds:

> For every (possibly probabilistic) adversary \(\mathcal{A}\) that runs in time at most \(t\) and
> makes at most \(q_d\) *decryption* queries (the number of encryption queries is unrestricted,
> but all queries are counted within the same time bound), we have  
> \[
> \mathsf{Adv}^{\mathsf{ind\text{-}cca}}_{\mathcal{A}}(\Pi)\;\le\;\epsilon .
> \]

In other words, no efficient adversary that is allowed to ask at most \(q_d\) adaptive
decryption queries can distinguish which of the two challenge messages was encrypted with
advantage larger than \(\epsilon\).

*The parameters*  

* **\(q_d\)** captures the allowed number of decryption‑oracle calls.  Often one writes
  \((q_e,q_d)\) to bound both encryption and decryption queries; here we only bound
  decryption because it is the “harder” resource for CCA security.  

* **\(t\)** is an upper bound on the total running time (including the time spent handling
  oracle queries).  

* **\(\epsilon\)** is a negligible function of the security parameter, e.g. \(\epsilon(\lambda)
  = \operatorname{negl}(\lambda)\).  When \(\epsilon\) is negligible we say the scheme is
  *IND‑CCA secure*.

---

### 3. Why IND‑CCA security matters in practice  

1. **Robustness against active attacks**  
   In many real‑world settings an attacker can **inject** or **modify** ciphertexts that
   victims will decrypt (e.g. TLS handshakes, email encryption, hybrid encryption in
   ciphertext‑policy ABE).  IND‑CCA guarantees that even if the attacker sees the result of
   decrypting *arbitrarily chosen* ciphertexts (except the challenge), the attacker still
   learns essentially no information about the underlying plaintext of a freshly created
   ciphertext.  Without this guarantee, adaptive chosen‑ciphertext attacks such as
   *Bleichenbacher’s PKCS#1 v1.5* attack on RSA would allow an adversary to recover the plaintext
   of a target ciphertext.

2. **Composition safety**  
   Cryptographic protocols frequently reuse a PKE scheme as a building block (e.g. encrypting
   a symmetric key in a hybrid scheme).  IND‑CCA security is *composable*: a ciphertext
   that is IND‑CCA secure can be safely used even when the surrounding protocol may leak
   decryption outcomes (error messages, timing information, etc.).  Schemes that are only
   IND‑CPA (secure against chosen‑plaintext attacks) can become insecure when combined with
   even a benign‑looking decryption oracle.

3. **Mitigation of “padding oracle” and related side‑channel attacks**  
   Many practical attacks exploit the fact that a decryption routine may behave differently
   depending on whether the ciphertext is well‑formed.  IND‑CCA security forces the
   construction to hide any such distinguishing information (e.g. by using OAEP for RSA or
   by employing authenticated encryption of the symmetric key), thus preventing an
   adversary from turning a decryption error into a useful oracle.

4. **Regulatory and standardization requirements**  
   Modern standards (e.g. PKCS #1 v2.2, NIST SP 800‑56B, ISO/IEC 18033‑2) explicitly require
   IND‑CCA‑type guarantees for public‑key encryption used in high‑value applications (digital
   signatures, key exchange, secure messaging).  Conforming to these standards ensures
   interoperability and legal compliance.

In summary, IND‑CCA security models the strongest realistic adversarial capabilities that a
PKE scheme can face in practice.  Proving a scheme \((q_d,t,\epsilon)\)-secure with negligible
\(\epsilon\) gives confidence that an implementation will remain confidential even when an
attacker can interact with the decryption functionality, which is precisely the setting of
many networked and interactive cryptographic protocols.  

---  

*End of answer.*
