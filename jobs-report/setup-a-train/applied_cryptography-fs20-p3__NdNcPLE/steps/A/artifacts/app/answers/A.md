# Question A

A public-key encryption scheme is a triple of algorithms \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\).

- \(\mathsf{KGen}\) is the key-generation algorithm. It takes as input a security parameter \(1^\lambda\) and outputs a public key \(pk\) and a corresponding secret/private key \(sk\). The public key is used for encryption and may be published; the secret key is used for decryption and must be kept private. Key generation may be randomized.

- \(\mathsf{Enc}\) is the encryption algorithm. It takes as input the public key \(pk\) and a plaintext/message \(m\) from the message space, and outputs a ciphertext \(c\). Public-key encryption is typically randomized, so we write
  \[
  c \leftarrow \mathsf{Enc}(pk,m).
  \]
  The ciphertext should hide \(m\) from anyone who does not know \(sk\).

- \(\mathsf{Dec}\) is the decryption algorithm. It takes as input the secret key \(sk\) and a ciphertext \(c\), and outputs either a plaintext \(m'\) or a special error symbol \(\bot\). It is usually deterministic:
  \[
  m' \leftarrow \mathsf{Dec}(sk,c).
  \]

**Correctness** means that decryption recovers the original plaintext whenever the scheme is used honestly. Formally, for every message \(m\) in the message space,
\[
\Pr\left[
  (pk,sk)\leftarrow \mathsf{KGen}(1^\lambda),\;
  c\leftarrow \mathsf{Enc}(pk,m),\;
  m'\leftarrow \mathsf{Dec}(sk,c)
  : m'=m
\right] = 1
\]
for a perfectly correct scheme. In many definitions, it is enough that this probability is overwhelming in the security parameter, i.e.
\[
\Pr[m'=m] \ge 1-\mathsf{negl}(\lambda),
\]
where the probability is over the randomness of \(\mathsf{KGen}\) and \(\mathsf{Enc}\).
