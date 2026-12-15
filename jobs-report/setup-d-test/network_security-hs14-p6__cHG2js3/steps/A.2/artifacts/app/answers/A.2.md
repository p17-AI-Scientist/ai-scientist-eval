# Answer A.2 — RSA vs. Diffie–Hellman Key Exchange

The main differences between RSA-based key exchange and Diffie–Hellman (DH) key exchange are:

### 1. Mechanism of key agreement

- **RSA-based key exchange**: One party (the initiator) *generates a session key* (e.g., a symmetric key) and *encrypts it* under the recipient's long-term RSA public key. Only the recipient, possessing the corresponding private key, can decrypt and recover the session key. The key is effectively *transmitted* (albeit encrypted) from one side to the other.

- **Diffie–Hellman key exchange**: Both parties *simultaneously contribute* to computing a shared secret. Each party selects a private value, computes a public value, and exchanges public values. The shared secret is then derived independently by each party using their own private value and the other party's public value. Neither party ever transmits the shared secret itself.

### 2. Perfect Forward Secrecy (PFS)

- **RSA**: Does **not** provide perfect forward secrecy. If the long-term RSA private key is compromised at any point, an adversary can decrypt all previously recorded (and stored) encrypted session keys, thereby recovering all past session keys.

- **DH** (particularly *ephemeral* DH, DHE or ECDHE): **Does** provide perfect forward secrecy when ephemeral (one-time) keys are used. Compromising a long-term private key reveals nothing about past session secrets, because each session uses independent, short-lived parameters.

### 3. Mathematical foundation

- **RSA** relies on the *integer factorisation* problem: given a large composite $N = p \cdot q$, it is computationally infeasible to recover the prime factors $p$ and $q$.

- **Diffie–Hellman** relies on the *computational Diffie–Hellman (CDH) problem* (or equivalently, the discrete logarithm problem) in a finite cyclic group: given $g, g^a \bmod p, g^b \bmod p$, it is infeasible to compute $g^{ab} \bmod p$.

### 4. Functional scope

- **RSA** is a general-purpose public-key cryptosystem that supports key exchange, encryption of arbitrary data, and digital signatures.

- **DH** is designed *exclusively* for key agreement. It cannot encrypt data or provide digital signatures on its own.

### Summary

The core distinction is that **RSA transmits an encrypted key** (a one-way key transport), whereas **DH constructs a shared secret collaboratively** (a two-sided key agreement). Consequently, DH (with ephemeral keys) provides perfect forward secrecy, while RSA does not.
