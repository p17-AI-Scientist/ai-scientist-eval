# Problem 2D: Sketch Proof of Generic Security for EtM

## Security Assumptions

1. **IND-CPA Secure Encryption Scheme**:
   - We assume that the symmetric encryption scheme (KGen_E, Enc, Dec) is IND-CPA secure. This means that an adversary cannot distinguish between the encryptions of two chosen plaintexts of its choice.

2. **Secure MAC Scheme**:
   - We assume that the MAC scheme (KGen_M, Tag, Vfy) is secure. This means that an adversary cannot forge a valid MAC tag for a new message it has not queried before.

## Proof Outline

1. **Security Reduction**:
   - To prove the generic security of the EtM construction, we show a security reduction. This involves demonstrating that if an adversary can break the security of the EtM construction, then that adversary can be used to break the security of at least one of the underlying primitives (i.e., the encryption scheme or the MAC scheme).

2. **IND-CPA Security of EtM**:
   - Suppose there exists an adversary \mathcal{A} that can distinguish between the encryptions of two chosen plaintexts m_0 and m_1 in the EtM construction.
   - We construct an adversary \mathcal{B} that uses \mathcal{A} to break the IND-CPA security of the underlying encryption scheme.
   - Adversary \mathcal{B} simulates the EtM construction for \mathcal{A} by generating an encryption key k_E using KGen_E and a MAC key k_M using KGen_M.
   - \mathcal{B} submits m_0 and m_1 to its own IND-CPA challenger and receives the encryption of m_b as c.
   - \mathcal{B} computes the MAC tag t = Tag(k_M, c) on the ciphertext c and sends (c, t) to \mathcal{A}.
   - If \mathcal{A} can distinguish between the encryptions, \mathcal{B} can use \mathcal{A}'s advantage to distinguish between m_0 and m_1, thus breaking the IND-CPA security of the underlying encryption scheme.

3. **INT-CTXT Security of EtM**:
   - Suppose there exists an adversary \mathcal{A} that can forge a valid ciphertext (c^*, t^*) for a plaintext m^* it has not queried before in the EtM construction.
   - We construct an adversary \mathcal{B} that uses \mathcal{A} to break the security of the underlying MAC scheme.
   - Adversary \mathcal{B} simulates the EtM construction for \mathcal{A} by generating an encryption key k_E using KGen_E and a MAC key k_M using KGen_M.
   - \mathcal{B} provides \mathcal{A} with access to an encryption oracle that encrypts plaintexts using Enc(k_E, m) and a MAC oracle that computes MAC tags using Tag(k_M, c).
   - If \mathcal{A} can forge a valid ciphertext (c^*, t^*), \mathcal{B} can use \mathcal{A}'s forgery to forge a valid MAC tag for c^*, thus breaking the security of the underlying MAC scheme.

## Conclusion

The EtM construction is generically secure as an AE scheme under the assumptions that the underlying symmetric encryption scheme is IND-CPA secure and the underlying MAC scheme is secure. The security reduction shows that if an adversary can break the security of the EtM construction, then it can be used to break the security of at least one of the underlying primitives.
