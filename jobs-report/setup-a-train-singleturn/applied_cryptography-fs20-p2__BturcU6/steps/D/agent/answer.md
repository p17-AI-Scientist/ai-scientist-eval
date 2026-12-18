# Sketch Proof of Generic Security for EtM Construction

To demonstrate that the EtM (Encrypt-then-MAC) construction is generically secure as an Authenticated Encryption (AE) scheme, we need to show that it provides both IND-CPA security and INT-CTXT security, assuming the underlying encryption scheme and MAC scheme are secure.

## Security Assumptions

1. **IND-CPA Security of Encryption Scheme**: The symmetric encryption scheme (KGen$_E$, Enc, Dec) is secure under chosen plaintext attacks. This means that an adversary cannot distinguish the encryptions of two chosen plaintexts of equal length with more than negligible probability.

2. **INT-CTXT Security of MAC Scheme**: The MAC scheme (KGen$_M$, Tag, Vfy) is secure against existential forgery under chosen message attacks. This means that an adversary cannot produce a valid MAC tag for a new message with more than negligible probability, even after seeing MAC tags for other messages.

## EtM Construction

The EtM construction works as follows:
- **Encryption**: To encrypt a plaintext \( m \) with associated data \( a \), generate a key \( k_E \) for the encryption scheme and a key \( k_M \) for the MAC scheme. Compute the ciphertext \( c = \text{Enc}_{k_E}(m) \) and the MAC tag \( t = \text{Tag}_{k_M}(a \| c) \). The output is \( (c, t) \).
- **Decryption**: To decrypt a ciphertext \( (c, t) \) with associated data \( a \), verify the MAC tag \( t \) using \( \text{Vfy}_{k_M}(a \| c, t) \). If the verification fails, output \( \bot \). Otherwise, decrypt \( c \) to obtain \( m = \text{Dec}_{k_E}(c) \).

## IND-CPA Security

To show that EtM is IND-CPA secure, consider an adversary \( \mathcal{A} \) that attacks the EtM scheme. We can construct an adversary \( \mathcal{B} \) that attacks the underlying encryption scheme.

1. **Game Setup**: The challenger generates keys \( k_E \) and \( k_M \) and provides \( \mathcal{A} \) with \( k_E \).
2. **Query Phase**: \( \mathcal{A} \) can make encryption queries. For each query \( (m_0, m_1, a) \), \( \mathcal{B} \) forwards \( (m_0, m_1) \) to its own challenger and receives \( c^* \). \( \mathcal{B} \) then computes \( t = \text{Tag}_{k_M}(a \| c^*) \) and returns \( (c^*, t) \) to \( \mathcal{A} \).
3. **Challenge Phase**: \( \mathcal{A} \) provides \( (m_0, m_1, a) \). \( \mathcal{B} \) forwards \( (m_0, m_1) \) to its challenger and receives \( c^* \). \( \mathcal{B} \) computes \( t = \text{Tag}_{k_M}(a \| c^*) \) and returns \( (c^*, t) \) to \( \mathcal{A} \).
4. **Guess Phase**: \( \mathcal{A} \) outputs a guess \( b' \). \( \mathcal{B} \) forwards this guess to its own challenger.

If \( \mathcal{A} \) can distinguish the challenge ciphertext, then \( \mathcal{B} \) can distinguish the challenge ciphertext of the underlying encryption scheme. By the IND-CPA security of the encryption scheme, \( \mathcal{B} \) has a negligible advantage, and thus \( \mathcal{A} \) also has a negligible advantage.

## INT-CTXT Security

To show that EtM is INT-CTXT secure, consider an adversary \( \mathcal{A} \) that attacks the EtM scheme. We can construct an adversary \( \mathcal{B} \) that attacks the underlying MAC scheme.

1. **Game Setup**: The challenger generates keys \( k_E \) and \( k_M \) and provides \( \mathcal{A} \) with \( k_E \).
2. **Query Phase**: \( \mathcal{A} \) can make encryption queries. For each query \( (m, a) \), \( \mathcal{B} \) computes \( c = \text{Enc}_{k_E}(m) \) and forwards \( (a \| c) \) to its own challenger to receive \( t \). \( \mathcal{B} \) then returns \( (c, t) \) to \( \mathcal{A} \).
3. **Forgery Phase**: \( \mathcal{A} \) outputs a forgery \( (c', t') \). \( \mathcal{B} \) checks if \( c' \) is a valid ciphertext. If it is, \( \mathcal{B} \) forwards \( (a \| c', t') \) to its own challenger to verify the MAC tag.

If \( \mathcal{A} \) can produce a valid forgery, then \( \mathcal{B} \) can produce a valid MAC tag for a new message, contradicting the INT-CTXT security of the MAC scheme. Therefore, \( \mathcal{A} \) has a negligible advantage.

## Conclusion

Assuming the underlying encryption scheme is IND-CPA secure and the MAC scheme is INT-CTXT secure, the EtM construction is generically secure as an AE scheme. This means that an adversary cannot distinguish the encryptions of chosen plaintexts or produce valid ciphertexts for new messages with more than negligible probability.
