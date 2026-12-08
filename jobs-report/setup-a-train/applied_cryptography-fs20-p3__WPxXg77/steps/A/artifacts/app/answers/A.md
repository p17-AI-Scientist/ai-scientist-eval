## Answer A

A public-key encryption (PKE) scheme is a triple of algorithms \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\).

- **\(\mathsf{KGen}\) (key generation):** This is a probabilistic algorithm that takes a security parameter \(1^\lambda\) as input and outputs a key pair
  \[
  (pk,sk)\leftarrow \mathsf{KGen}(1^\lambda),
  \]
  where \(pk\) is the public encryption key and \(sk\) is the corresponding secret decryption key. The public key may be published; the secret key must be kept private.

- **\(\mathsf{Enc}\) (encryption):** This is a probabilistic algorithm that takes the public key \(pk\) and a message \(m\) from the message space \(\mathcal{M}\) as input and outputs a ciphertext
  \[
  c\leftarrow \mathsf{Enc}(pk,m).
  \]
  Encryption uses randomness so that encrypting the same message twice need not produce the same ciphertext.

- **\(\mathsf{Dec}\) (decryption):** This algorithm takes the secret key \(sk\) and a ciphertext \(c\) as input and outputs either a message \(m'\) or a special error symbol \(\bot\):
  \[
  m'\leftarrow \mathsf{Dec}(sk,c).
  \]
  It is intended to recover the message that was encrypted under the corresponding public key.

**Correctness of a PKE scheme:** A PKE scheme is correct if, for every security parameter \(\lambda\), every honestly generated key pair \((pk,sk)\leftarrow \mathsf{KGen}(1^\lambda)\), and every message \(m\in\mathcal{M}\), decryption recovers \(m\) with overwhelming probability over the randomness used by \(\mathsf{KGen}\) and \(\mathsf{Enc}\). That is,
\[
\Pr\left[\mathsf{Dec}(sk,\mathsf{Enc}(pk,m))=m\right]\ge 1-\mathsf{negl}(\lambda).
\]
In the case of perfect correctness, this probability equals \(1\) for all valid key pairs and all messages.
