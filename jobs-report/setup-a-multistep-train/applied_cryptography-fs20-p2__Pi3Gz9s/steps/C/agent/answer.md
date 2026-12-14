```markdown
# Problem 2, Question C: Generic Security and E&M Construction

## Generic Security

**Definition:**
Generic security in the context of authenticated encryption (AE) refers to the security of a construction that relies solely on the security properties of its underlying primitives (e.g., symmetric encryption and MAC schemes) without assuming any specific structure or additional properties beyond those guaranteed by the primitives themselves. A generically secure AE scheme should achieve IND-CPA and INT-CTXT security based on the assumed security of the underlying encryption and MAC schemes.

## E&M Construction and Generic Security

**Explanation:**
The E&M construction encrypts the plaintext and computes the MAC of the plaintext separately. This construction does not achieve generic security because it is vulnerable to certain attacks that exploit the independence of the encryption and MAC processes.

**Attack Scenario:**
Consider an adversary that has access to the encryption oracle. The adversary can submit a plaintext \(m\) to the oracle and obtain the corresponding ciphertext \(c\) and tag \(t\). The adversary can then modify the plaintext \(m\) to \(m'\) and compute the tag \(t'\) for \(m'\) using the MAC scheme. The adversary can then submit the ciphertext \(c\) and the tag \(t'\) to the decryption oracle. If the decryption oracle accepts the ciphertext and tag, the adversary can distinguish between the encryptions of \(m\) and \(m'\), violating IND-CPA security.

**Conclusion:**
The E&M construction does not achieve generic security because it does not prevent the adversary from exploiting the independence of the encryption and MAC processes to violate the security properties of the AE scheme. Specifically, the E&M construction is vulnerable to the "plaintext shuffling" attack, where an adversary can modify the plaintext and compute the corresponding tag without knowledge of the encryption key, potentially leading to a violation of IND-CPA security.
```
