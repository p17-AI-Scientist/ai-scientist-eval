# Problem 2, Question D

## Sketch Proof of EtM's Generic Security

The EtM (Encrypt-then-MAC) construction is generically secure as an AE scheme under the following security assumptions about the component schemes:

1. The symmetric encryption scheme is IND-CPA secure.
2. The MAC scheme is existentially unforgeable under chosen message attacks (EUFMAC secure).

### Proof

#### IND-CPA Security

To prove that EtM is IND-CPA secure, we assume that the underlying symmetric encryption scheme is IND-CPA secure. The EtM construction first encrypts the plaintext using the symmetric encryption scheme. Since the encryption scheme is IND-CPA secure, an adversary cannot distinguish between the encryptions of two chosen plaintexts. The MAC step does not affect the confidentiality of the ciphertext, as the MAC is computed over the ciphertext and not the plaintext. Therefore, the EtM construction inherits the IND-CPA security from the underlying symmetric encryption scheme.

#### INT-CTXT Security

To prove that EtM is INT-CTXT secure, we assume that the underlying MAC scheme is EUFMAC secure. The EtM construction computes the MAC of the ciphertext and appends it to the ciphertext. Since the MAC scheme is EUFMAC secure, an adversary cannot create a valid ciphertext-tag pair without knowledge of the MAC key. Even if the adversary can modify the ciphertext, the corresponding tag will not be valid unless the adversary knows the MAC key. Therefore, the EtM construction inherits the INT-CTXT security from the underlying MAC scheme.

### Conclusion

The EtM construction is generically secure as an AE scheme under the security assumptions that the underlying symmetric encryption scheme is IND-CPA secure and the underlying MAC scheme is EUFMAC secure. The proof relies on the fact that the EtM construction combines the security properties of the component schemes in a way that does not introduce any new vulnerabilities.