# Sketch Proof of EtM Construction's Generic Security

## Security Assumptions

To prove that the EtM (Encrypt-then-MAC) construction is generically secure as an Authenticated Encryption (AE) scheme, we make the following security assumptions about the component schemes:

1. **Symmetric Encryption Scheme**: We assume that the symmetric encryption scheme is secure under the Indistinguishability under Chosen Plaintext Attacks (IND-CPA) security notion. This means that an adversary cannot distinguish between the encryptions of two chosen plaintexts.

2. **MAC Scheme**: We assume that the MAC scheme is secure under the Integrity of Ciphertexts (INT-CTXT) security notion. This means that an adversary cannot create a valid MAC tag for a ciphertext that they have not seen before.

## Sketch Proof

The EtM construction involves two main steps:

1. **Encrypt the Plaintext**: The plaintext is first encrypted using the symmetric encryption scheme to produce a ciphertext.

2. **Compute the MAC Tag**: The ciphertext is then authenticated using the MAC scheme to produce a MAC tag.

### IND-CPA Security

To prove that the EtM construction is secure under IND-CPA, we consider an adversary who tries to distinguish between the encryptions of two chosen plaintexts. The adversary can query the encryption oracle with the two plaintexts and receive the corresponding ciphertexts. However, since the symmetric encryption scheme is secure under IND-CPA, the adversary cannot distinguish between the ciphertexts. Therefore, the EtM construction inherits the IND-CPA security from the underlying symmetric encryption scheme.

### INT-CTXT Security

To prove that the EtM construction is secure under INT-CTXT, we consider an adversary who tries to create a valid MAC tag for a ciphertext that they have not seen before. The adversary can query the MAC oracle with the ciphertext and receive the corresponding MAC tag. However, since the MAC scheme is secure under INT-CTXT, the adversary cannot create a valid MAC tag for a ciphertext that they have not seen before. Therefore, the EtM construction inherits the INT-CTXT security from the underlying MAC scheme.

### Combined Security

By combining the IND-CPA security of the symmetric encryption scheme and the INT-CTXT security of the MAC scheme, the EtM construction achieves generic security as an AE scheme. This means that the EtM construction provides both confidentiality and integrity guarantees, ensuring that the encrypted data remains confidential and that any tampering with the ciphertext can be detected.

## Conclusion

The EtM construction is generically secure as an AE scheme under the security assumptions that the symmetric encryption scheme is secure under IND-CPA and the MAC scheme is secure under INT-CTXT. The EtM construction inherits these security properties from the component schemes, providing a robust security guarantee for authenticated encryption.