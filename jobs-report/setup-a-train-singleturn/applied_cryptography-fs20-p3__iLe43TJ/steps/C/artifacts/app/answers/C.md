# Question C (2 points)

**Why a PKE scheme whose encryption algorithm `Enc` is deterministic cannot be IND‑CCA secure**

---

### 1.  Deterministic encryption leaks equality of messages  

If `Enc` is deterministic, then for any public key `pk` and any plaintext `m` we have  

\[
\forall m_1,m_2:\; m_1=m_2 \Longleftrightarrow \mathrm{Enc}_{pk}(m_1)=\mathrm{Enc}_{pk}(m_2).
\]

Thus the ciphertext is a *function* of the plaintext only (and the public key), and the same plaintext always produces the same ciphertext.

---

### 2.  IND‑CCA game and the adversary’s strategy  

Recall the IND‑CCA game for a public‑key encryption scheme \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\):

1. Challenger runs \((pk,sk)\leftarrow\mathsf{KGen}()\) and gives `pk` to the adversary `A`.  
2. `A` may make *any* number of decryption queries to a **decryption oracle** \(\mathcal{O}_{dec}\) (except on the challenge ciphertext).  
3. `A` chooses two equal‑length messages \(m_0,m_1\) and sends them to the challenger.  
4. Challenger picks a random bit \(b\in\{0,1\}\) and returns the challenge ciphertext  

   \[
   c^*:=\mathsf{Enc}_{pk}(m_b).
   \]

5. `A` may continue to query \(\mathcal{O}_{dec}\) (still never on \(c^*\)).  
6. Finally `A` outputs a guess \(b'\).  The advantage of `A` is  

   \[
   \operatorname{Adv}_{\mathsf{PKE}}^{\mathsf{IND\mbox{-}CCA}}(A)=\bigl| \Pr[b'=b]-\tfrac12 \bigr|.
   \]

A scheme is \((q_d,t,\varepsilon)\)-IND‑CCA secure if every adversary running in time ≤ \(t\) and making at most \(q_d\) decryption queries has advantage ≤ \(\varepsilon\).

---

### 3.  A trivial distinguishing attack when `Enc` is deterministic  

Because `Enc` is deterministic, the adversary can compute the encryptions of its two candidate messages *by itself* (the public key is known).  

**Attack algorithm \(\mathcal{A}\):**

1. Receive `pk`.  
2. Choose any two messages \(m_0,m_1\) of equal length (the same pair that will be submitted in the challenge).  
3. Compute  

   \[
   c_0:=\mathsf{Enc}_{pk}(m_0),\qquad c_1:=\mathsf{Enc}_{pk}(m_1).
   \]

4. Submit \((m_0,m_1)\) to the challenger and receive the challenge ciphertext \(c^{*}\).  
5. Compare \(c^{*}\) with the two locally computed ciphertexts:

   \[
   \text{if }c^{*}=c_0\text{ output }b'=0,\; \text{else output }b'=1 .
   \]

Because `Enc` is deterministic, exactly one of the equalities holds, namely \(c^{*}=c_b\).  Hence `A` always guesses the correct bit, i.e.

\[
\Pr[b'=b]=1\quad\Longrightarrow\quad\operatorname{Adv}=|1-\tfrac12|=\tfrac12 .
\]

The attack uses **no decryption queries**, runs in polynomial time (just two encryptions), and succeeds with overwhelming advantage \(1/2\).  Consequently the scheme violates IND‑CCA security for any non‑trivial \(\varepsilon\).

---

### 4.  Formal conclusion  

Since a deterministic encryption algorithm allows an adversary to compute the encryption of any chosen plaintext, the IND‑CCA game becomes trivial: the adversary can distinguish the two challenge messages perfectly without ever invoking the decryption oracle. Therefore *any* public‑key encryption scheme with a deterministic `Enc` cannot satisfy the IND‑CCA definition; it is insecure even against a computationally bounded adversary making zero decryption queries.

Thus, to achieve IND‑CCA security, the encryption function **must be probabilistic (or stateful)**, introducing enough randomness so that the same plaintext can map to many possible ciphertexts, preventing the above equality‑testing attack. ∎
