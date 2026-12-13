# Question C.1: Why Code Signing Is Not a Complete Defense Against Malware

## Answer

Code signing is **not** a complete defense against malware because digital signatures solve only the problems of **authenticity** and **integrity**, but they do **not** solve the problem of **malicious intent**.

### What Code Signing Guarantees

A digital signature provides two cryptographic guarantees:

1. **Authenticity**: The signature proves that the code was produced (signed) by the entity holding the corresponding private key. In other words, *who* wrote the code is verified.
2. **Integrity**: The signature is computed over the entire code content. If the code has been altered in any way after signing, signature verification will fail. In other words, *what* is in the code has not been tampered with since it was signed.

### What Code Signing Does **Not** Guarantee

**Code signing does not guarantee that the code is benign or non-malicious.** Specifically:

- **A developer can intentionally write and distribute malicious software and sign it.** The signature verifies that *this* code came from that developer and has not been modified — but it provides no information about whether the developer's intent was harmful. Malware written and shipped by its own author will pass signature verification without question.

- **A compromised developer can have their private key stolen**, allowing an attacker to sign malware while still impersonating the legitimate developer. In this case, the signature is technically valid, but the code was not authored by the key holder.

- **Older valid signatures can be reused** against updated malicious versions of software if the verification policy does not check revocation or enforce time-bound validity properly.

### Cryptographic Perspective

The fundamental cryptographic problem solved by digital signatures is **non-repudiation** and **data integrity** under a public-key infrastructure (PKI). Formally, a signature scheme guarantees:

$$\text{Verify}(pk, m, \sigma) = 1 \iff \text{the message } m \text{ was signed by the holder of } sk$$

This is equivalent to proving:

$$\text{Signer}(m) = \text{owner}(sk) \quad \text{and} \quad \text{Content}(m) \text{ is unaltered since signing.}$$

However, this says **nothing** about:

$$\text{Behavior}(m) \quad \text{or} \quad \text{Intent}(\text{Signer}(m))$$

In other words, the signature is a guarantee about the **origin** and **fidelity** of the code, not about its **correctness** or **harmlessness**.

### Conclusion

Code signing provides a valuable but **limited** defense: it prevents **unauthorized** modification and helps attribute software to its publisher. It does **not** prevent a trusted publisher from deliberately distributing malware. To defend against this threat, additional mechanisms such as **behavioral analysis**, **sandboxing**, **reputation systems**, and **zero-trust execution policies** are required alongside code signing.
