# Problem 2 – Authenticated Encryption  
**Answer file:** `/app/answers/F.md`

---  

## Using a Key‑Derivation Function (KDF) to separate the keys

Let  

* \(k\) be a **master secret** supplied by the system (e.g. output of a high‑entropy KGen).  
* \(\mathsf{KDF} : \{0,1\}^* \times \{0,1\}^* \rightarrow \{0,1\}^\lambda\) be a **cryptographic key‑derivation function** (e.g. HKDF, PBKDF2, a PRF‑based extractor).  
* The KDF is required to be *pseudorandom*: for any two distinct labels the derived keys are computationally indistinguishable from independent random keys.

### Construction  

1. **Derive the encryption key**  

   \[
   k_E \;:=\; \mathsf{KDF}(k,\; \text{``enc''}) .
   \]

2. **Derive the MAC key**  

   \[
   k_M \;:=\; \mathsf{KDF}(k,\; \text{``mac''}) .
   \]

3. Run the **Encrypt‑then‑MAC** composition with the *derived* keys \((k_E,k_M)\) as in Question D.

### Why this fixes the attacks of the EtM example  

| Issue in the example | How the KDF solves it |
|----------------------|-----------------------|
| **Key reuse creates algebraic relations** between ciphertext blocks and MAC tags (the tag is a CBC‑MAC of the ciphertext that uses the same block‑cipher key). | By feeding the master key into a *domain‑separated* KDF, the encryption algorithm receives a key \(k_E\) that is **independent** (computationally) from the MAC key \(k_M\). The block‑cipher is still the same primitive, but it is keyed with two *unrelated* keys, so the linear relation that allowed the attacker to manipulate the IV and keep the tag unchanged no longer holds. |
| **Confidentiality break**: the adversary distinguished two messages because the first ciphertext block and the MAC tag were both deterministic functions of the *same* key and the random IV. | With independent keys, the tag is a PRF of the ciphertext under \(k_M\) while the ciphertext itself is generated under \(k_E\). The tag behaves like a *random* value from the point of view of an adversary who does not know \(k_M\); therefore observing the tag gives no information about the plaintext, and the IND‑CPA reduction (Theorem D) applies. |
| **Integrity break**: the forgery exploited a relation between the CBC‑MAC of the original ciphertext and a reordered ciphertext, again because the MAC key equaled the encryption key. | When the keys are independent, re‑ordering or modifying the ciphertext changes the input to the MAC **without** a predictable effect on the tag; any such modification requires a fresh valid MAC on a *new* message, which is exactly the UNF‑CMA problem. Hence the adversary’s probability of forging a valid tag is bounded by the MAC’s negligible forgery advantage. |

### Formal justification  

Assume the KDF is a **random‑oracle‑secure PRF**. Then the pair \((k_E,k_M)\) is *distribution‑wise* identical to two independent uniformly random \(\lambda\)‑bit keys. The generic security proof of EtM (Question D) holds *unchanged* under this substitution, because the proof only requires that the encryption key and the MAC key be **independent**. Consequently the composed scheme achieves full AE security.

---

**Conclusion.**  
A properly designed, domain‑separated KDF takes a single master secret and expands it into two independent keys, one for CBC‑encryption and one for CBC‑MAC. This eliminates the algebraic coupling that caused both confidentiality and integrity attacks in the same‑key EtM example, restoring the generic security guarantees of the Encrypt‑then‑MAC paradigm. ∎
