# Answer to Question D: EtM is generically secure

Let
\[
\Pi_E=(\mathrm{KGen}_E,\mathrm{Enc},\mathrm{Dec})
\]
be a symmetric encryption scheme and
\[
\Pi_M=(\mathrm{KGen}_M,\mathrm{Tag},\mathrm{Vfy})
\]
be a MAC. The Encrypt-then-MAC (EtM) scheme is:

- **Key generation:** choose independent keys
  \[
  K_E\leftarrow \mathrm{KGen}_E(1^\lambda),\qquad
  K_M\leftarrow \mathrm{KGen}_M(1^\lambda),
  \]
  and set \(K=(K_E,K_M)\).

- **Encryption:**
  \[
  C\leftarrow \mathrm{Enc}_{K_E}(m),\qquad
  T\leftarrow \mathrm{Tag}_{K_M}(C),
  \]
  and output \((C,T)\). With associated data/nonces, the tag is computed on the entire tuple \((N,A,C)\), and the nonce/AD is also part of the ciphertext tuple.

- **Decryption:** on input \((C,T)\),
  \[
  \text{if } \mathrm{Vfy}_{K_M}(C,T)=0 \text{ return } \bot;
  \]
  otherwise compute \(m\leftarrow \mathrm{Dec}_{K_E}(C)\) and return \(m\) (or \(\bot\) if \(\mathrm{Dec}\) fails).

Thus the tag is verified **before** decryption.

## Security assumptions

I make the following standard assumptions.

1. **Correctness:** For all keys and messages,
   \[
   \mathrm{Dec}_{K_E}(\mathrm{Enc}_{K_E}(m))=m
   \]
   except with negligible probability, and
   \[
   \mathrm{Vfy}_{K_M}(C,\mathrm{Tag}_{K_M}(C))=1.
   \]
   Hence EtM is correct.

2. **Encryption is IND-CPA secure:** every probabilistic polynomial-time adversary with access to a left-or-right encryption oracle has negligible advantage.

3. **MAC is strongly unforgeable under chosen-message attack (sUF-CMA):** every probabilistic polynomial-time adversary with a \(\mathrm{Tag}_{K_M}\) oracle cannot output a new valid pair \((C^*,T^*)\) with non-negligible probability. “Strong” means that even if \(C^*\) was previously queried to the tag oracle, a new valid tag \(T^*\neq T\) for the same \(C^*\) still counts as a forgery. If the MAC is deterministic, strong unforgeability is equivalent to the usual notion for new messages.

4. **Keys are independent**, and the MAC is computed over the entire ciphertext (and associated data/nonce). In the nonce-based setting, the adversary is nonce-respecting.

Under these assumptions, EtM is an AE-secure scheme, i.e. it is IND-CPA secure and INT-CTXT secure.

---

## 1. EtM is IND-CPA secure

We reduce IND-CPA security of EtM to IND-CPA security of the underlying encryption scheme. The MAC key is irrelevant for privacy.

Let \(\mathcal A\) be an IND-CPA adversary against EtM. Construct an IND-CPA adversary \(\mathcal B\) against \(\Pi_E\) as follows.

\(\mathcal B\) receives a left-or-right encryption oracle
\[
\mathrm{LR}_b(m_0,m_1)=\mathrm{Enc}_{K_E}(m_b)
\]
for the underlying encryption scheme. It chooses an independent MAC key \(K_M\leftarrow \mathrm{KGen}_M(1^\lambda)\).

When \(\mathcal A\) makes an EtM left-or-right query \((m_0,m_1)\) with \(|m_0|=|m_1|\), \(\mathcal B\) does:

1. Query its own oracle to obtain
   \[
   C\leftarrow \mathrm{LR}_b(m_0,m_1)=\mathrm{Enc}_{K_E}(m_b).
   \]
2. Compute
   \[
   T\leftarrow \mathrm{Tag}_{K_M}(C).
   \]
3. Return \((C,T)\) to \(\mathcal A\).

This is exactly the EtM left-or-right encryption of \(m_b\): the same key \(K_E\), the same encryption scheme, and the same deterministic tag computed on the ciphertext using the known independent MAC key. Therefore \(\mathcal B\) perfectly simulates the EtM IND-CPA game for the same challenge bit \(b\). Hence
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(\mathcal A)
=
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi_E}(\mathcal B).
\]
Since \(\Pi_E\) is IND-CPA secure, the right-hand side is negligible. Therefore EtM is IND-CPA secure.

Notice that MAC security is not needed for this part; it is enough that the MAC key is independent and the tag is computed only after the ciphertext is fixed.

---

## 2. EtM is INT-CTXT secure

We reduce INT-CTXT security of EtM to sUF-CMA security of the MAC.

Let \(\mathcal A\) be an INT-CTXT adversary against EtM. Suppose \(\mathcal A\) makes at most \(q_d\) decryption queries and then possibly outputs a final ciphertext. If the INT-CTXT definition gives no decryption oracle, the argument below is simpler: we only consider the final output as the single candidate.

Construct an sUF-CMA adversary \(\mathcal B\) against the MAC. \(\mathcal B\) chooses an encryption key \(K_E\leftarrow \mathrm{KGen}_E(1^\lambda)\) and has access to the MAC tag oracle \(\mathrm{Tag}_{K_M}(\cdot)\).

\(\mathcal B\) simulates \(\mathcal A\)'s encryption oracle as follows: on input \(m\), compute
\[
C\leftarrow \mathrm{Enc}_{K_E}(m),
\]
query its MAC oracle to get \(T\leftarrow \mathrm{Tag}_{K_M}(C)\), return \((C,T)\), and store \((C,T)\) together with \(m\).

To handle decryption queries, \(\mathcal B\) guesses an index \(j\in\{1,\dots,q_d+1\}\), where the last index corresponds to \(\mathcal A\)'s final output if it produces one. For each decryption query \((C,T)\):

- If \((C,T)\) was previously returned by the simulated encryption oracle, then \(\mathcal B\) knows the corresponding plaintext \(m\), so it returns \(m\).
- If \((C,T)\) is new, and this is the \(j\)-th new candidate, then \(\mathcal B\) outputs \((C,T)\) as its MAC forgery and stops.
- Otherwise \(\mathcal B\) returns \(\bot\).

Now suppose \(\mathcal A\) successfully forges a valid EtM ciphertext, i.e. it produces a ciphertext \((C^*,T^*)\) that was never returned by the encryption oracle and for which
\[
\mathrm{AE\text{-}Dec}_{K_E,K_M}(C^*,T^*)\neq\bot.
\]
Because EtM verifies first and decrypts second, this means
\[
\mathrm{Vfy}_{K_M}(C^*,T^*)=1.
\]
Let \(j^*\) be the first time \(\mathcal A\) submits such a valid new ciphertext (or its final output). If \(\mathcal B\) guessed \(j=j^*\), then all earlier new candidates were invalid, so answering them with \(\bot\) was correct. At the \(j^*\)-th candidate, \(\mathcal B\) outputs \((C^*,T^*)\).

This output is a valid MAC forgery:

- If \(C^*\) was never queried to the MAC oracle, then \((C^*,T^*)\) is a standard existential forgery.
- If \(C^*\) was previously queried to the MAC oracle as part of a ciphertext returned by encryption, then since the EtM ciphertext \((C^*,T^*)\) is new, we must have \(T^*\neq T\) for the previously returned tag \(T\). Thus \((C^*,T^*)\) is a new valid tag for an already queried message, which is exactly a strong forgery.

Therefore, if \(\mathcal A\) wins with probability
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A),
\]
then \(\mathcal B\) wins its sUF-CMA game with probability at least
\[
\frac{1}{q_d+1}\,
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A),
\]
because \(\mathcal B\) has probability \(1/(q_d+1)\) of guessing the first successful candidate. Hence
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A)
\le
(q_d+1)\,
\mathrm{Adv}^{\mathrm{suf\text{-}cma}}_{\Pi_M}(\mathcal B).
\]
Since \(q_d\) is polynomial and the MAC is sUF-CMA secure, the right-hand side is negligible. Therefore EtM is INT-CTXT secure.

---

## Conclusion

Combining the two parts, for any EtM adversary \(\mathcal A\) using polynomial resources,
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{EtM}}(\mathcal A)
\]
and
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{EtM}}(\mathcal A)
\]
are both negligible, assuming \(\Pi_E\) is IND-CPA secure and \(\Pi_M\) is sUF-CMA secure with independent keys and with the MAC covering the entire ciphertext.

Therefore EtM is **generically secure** as an authenticated encryption scheme: IND-CPA encryption plus a strongly unforgeable MAC yields an AE-secure scheme, without requiring any special additional properties of the encryption or MAC beyond their standard security notions.
