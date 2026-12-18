# Problem 2 – Question A  
**Authenticated Encryption (AE): IND‑CPA + INT‑CTXT security**  

Below we give formal definitions of the two constituent security notions for an authenticated‑encryption scheme \(\Pi=(\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\).  The definitions are stated as indistinguishability games; the adversary’s advantage is defined from the success probability in each game.  We then state what it means for an AE scheme to be *secure* with respect to the adversary’s resources.

---

## 1.  IND‑CPA (Indistinguishability under Chosen‑Plaintext Attack)

### Game \(\mathsf{G}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A})\)

1. **Setup.**  
   The challenger runs \((\mathsf{sk},\mathsf{pk})\leftarrow\mathsf{KeyGen}(1^\lambda)\) and gives \(\mathsf{pk}\) (or the secret key, depending on the model) to the adversary \(\mathcal{A}\).  \(\lambda\) is the security parameter.

2. **Query phase.**  
   \(\mathcal{A}\) may adaptively issue any number \(q\) of encryption queries of the form  
   \[
   (m,\mathsf{ad})\in\{0,1\}^* \times \{0,1\}^*
   \]
   (message \(m\) and associated data \(\mathsf{ad}\)).  
   For each query the challenger returns the ciphertext  
   \[
   c \leftarrow \mathsf{Enc}_{\mathsf{sk}}(m,\mathsf{ad}).
   \]

3. **Challenge.**  
   \(\mathcal{A}\) outputs two equal‑length messages \(m_0,m_1\) and an associated data string \(\mathsf{ad}^*\).  
   The challenger samples a random bit \(b\gets\{0,1\}\) and returns the *challenge ciphertext*  
   \[
   c^* \leftarrow \mathsf{Enc}_{\mathsf{sk}}(m_b,\mathsf{ad}^*).
   \]

4. **Post‑challenge queries.**  
   \(\mathcal{A}\) may continue to query the encryption oracle (but *not* the decryption oracle) on any messages *other than* \((m_0,\mathsf{ad}^*)\) and \((m_1,\mathsf{ad}^*)\).

5. **Guess.**  
   Finally \(\mathcal{A}\) outputs a bit \(b'\).  The game **outputs 1** iff \(b' = b\).

### Advantage

\[
\operatorname{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A})
:=\Bigl|\Pr\bigl[\mathsf{G}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A})=1\bigr]-\tfrac12\Bigr|.
\]

The probability is over the key generation, the random bit \(b\), and any internal randomness of \(\mathcal{A}\) and the encryption algorithm.

### Security requirement  

\(\Pi\) is **IND‑CPA secure** if for every probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) making at most \(q\) encryption queries and running in time \(t\),

\[
\operatorname{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A}) \leq \operatorname{negl}(\lambda).
\]

Here \(\operatorname{negl}(\cdot)\) denotes a negligible function in the security parameter \(\lambda\).  In words: any feasible adversary’s distinguishing advantage must be vanishingly small.

---

## 2.  INT‑CTXT (Integrity of Ciphertexts)

### Game \(\mathsf{G}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A})\)

1. **Setup.**  
   As before, generate \((\mathsf{sk},\mathsf{pk})\leftarrow\mathsf{KeyGen}(1^\lambda)\) and give \(\mathsf{pk}\) to \(\mathcal{A}\).

2. **Encryption oracle.**  
   \(\mathcal{A}\) may request encryptions of any pair \((m,\mathsf{ad})\).  
   The challenger returns \(c \leftarrow \mathsf{Enc}_{\mathsf{sk}}(m,\mathsf{ad})\).

3. **Forgery attempt.**  
   After any number of queries, \(\mathcal{A}\) outputs a *candidate ciphertext* \((c',\mathsf{ad}')\).

4. **Verification.**  
   The challenger computes \(\mathsf{Dec}_{\mathsf{sk}}(c',\mathsf{ad}')\).  
   The game **outputs 1** (the adversary *wins*) iff

   * \(\mathsf{Dec}_{\mathsf{sk}}(c',\mathsf{ad}')\neq\bot\) (the ciphertext is *valid*), and  
   * \((c',\mathsf{ad}')\) was **not** previously returned by the encryption oracle (i.e., the forgery is *fresh*).

### Advantage

\[
\operatorname{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A})
:=\Pr\bigl[\mathsf{G}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A})=1\bigr].
\]

### Security requirement  

\(\Pi\) provides **ciphertext integrity** if for every PPT adversary \(\mathcal{A}\) that makes at most \(q\) encryption queries and runs in time \(t\),

\[
\operatorname{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A}) \leq \operatorname{negl}(\lambda).
\]

In other words, any feasible adversary’s probability of forging a new, accepted ciphertext must be negligible.

---

## 3.  Secure Authenticated Encryption

An **AE scheme** \(\Pi\) is considered **secure** when it satisfies *both* notions simultaneously:

\[
\forall\;\text{PPT }\mathcal{A}:\;
\operatorname{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A})+\operatorname{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A})
\leq \operatorname{negl}(\lambda).
\]

Equivalently, there exist two (possibly different) negligible functions \(\mu_{\text{cpa}}(\lambda),\mu_{\text{ctxt}}(\lambda)\) such that every PPT adversary with runtime bounded by a polynomial \(t(\lambda)\), making at most a polynomial number \(q(\lambda)\) of encryption queries, enjoys

\[
\operatorname{Adv}^{\mathsf{ind\text{-}cpa}}_{\Pi}(\mathcal{A})\le\mu_{\text{cpa}}(\lambda),
\qquad
\operatorname{Adv}^{\mathsf{int\text{-}ctxt}}_{\Pi}(\mathcal{A})\le\mu_{\text{ctxt}}(\lambda).
\]

Thus, **confidentiality** (ciphertexts reveal no information about the plaintexts) and **authenticity** (any accepted ciphertext must have been produced by the legitimate encryptor) hold against any adversary whose computational resources are polynomial in the security parameter.  When both conditions are met we say that \(\Pi\) achieves *authenticated encryption*.

---  

*The diagrams commonly used in exam solutions are omitted here for brevity, but the textual description above fully specifies the two games and the corresponding advantage definitions.*
