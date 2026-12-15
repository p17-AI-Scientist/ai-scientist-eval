# Question F – Using a KDF to avoid key‑reuse in EtM

## 1. The problem
In the EtM example of Question E the *same* secret key \(K\) was used for both CBC encryption and CBC‑MAC.  The attacks exploited two facts:
1. The MAC tag is a deterministic function of the ciphertext, so the tag leaks information about the underlying plaintext (confidentiality break).
2. Because encryption and MAC share the same key, the algebraic relationship between the CBC encryption and the CBC‑MAC allows an adversary to forge a valid tag for a modified ciphertext (integrity break).
The generic EtM security theorem requires **independent keys** for the two primitives; re‑using a key invalidates the reduction.

## 2. Key Derivation Function (KDF) remedy
A *Key Derivation Function* \(\mathsf{KDF}\) is a deterministic, collision‑resistant, pseudorandom function that expands a master secret into several independent sub‑keys.  A standard way to harden EtM is:
1. Run the usual key‑generation algorithm to obtain a **master key** \(K_{\text{master}}\) of length \(\lambda\) bits.
2. Derive two disjoint keys by feeding distinct *labels* (or counters) to the KDF:
   \[\begin{aligned}
   K_E &= \mathsf{KDF}(K_{\text{master}},\;\text{``enc''}) \\
   K_M &= \mathsf{KDF}(K_{\text{master}},\;\text{``mac''})
   \end{aligned}\]
   The labels ensure that the outputs are computationally independent even though they originate from the same master secret.
3. Use \(K_E\) exclusively for the CBC encryption primitive and \(K_M\) exclusively for the CBC‑MAC primitive in the EtM construction.

## 3. Why the KDF fixes the attacks
### Confidentiality
The MAC tag is now a deterministic function of \(K_M\) and the ciphertext, while the ciphertext itself depends on \(K_E\).  Because \(K_E\) and \(K_M\) are *independent pseudorandom* strings, knowledge of the tag reveals no information about the ciphertext (and thus about the plaintext).  The IND‑CPA reduction in the EtM theorem applies unchanged, giving the adversary only a negligible advantage.

### Integrity
The forgery attack of Question E relied on the algebraic relation
\[t = E_{K}(C \oplus E_{K}(IV))\]
where the same key \(K\) appears in *both* the inner and outer encryption calls.  After key separation the tag becomes
\[t = E_{K_M}(C \oplus E_{K_E}(IV)),\]
which involves *two independent keys*.  The XOR‑translation property that enabled the attacker to keep the tag unchanged after shifting \((IV, C)\) no longer holds: altering the ciphertext changes the inner term \(E_{K_E}(IV)\), but the outer MAC uses a *different* key \(K_M\) that cannot be adapted to compensate for the change.  Consequently any modification of a valid ciphertext results in a tag that fails verification with overwhelming probability.  The INT‑CTXT reduction to MAC unforgeability now goes through, and the forgery advantage is negligible.

## 4. Formal security statement
Assume the KDF satisfies the standard **pseudorandomness** property: for any PPT distinguisher, the output of \(\mathsf{KDF}(K_{\text{master}},\cdot)\) is indistinguishable from a uniform random string of the same length.  Then the derived keys \(K_E\) and \(K_M\) are *independent* and each is a uniformly random secret.  Under these conditions the EtM construction with the derived keys meets the generic security theorem proved in Question D.  In other words:
- If the underlying CBC encryption is IND‑CPA and the CBC‑MAC is SUF‑CMA, **and** the keys are obtained via an independent‑key KDF, the resulting scheme is a secure AE scheme.

Hence, a KDF provides a simple, well‑studied method to avoid the key‑reuse pitfall demonstrated in Question E and restores both confidentiality and integrity for the EtM composition.
