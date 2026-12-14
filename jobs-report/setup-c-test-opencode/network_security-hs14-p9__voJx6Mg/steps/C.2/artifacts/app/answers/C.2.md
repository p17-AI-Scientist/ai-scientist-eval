# Question C.2: Storing Verification Keys in Publicly Readable Files — Is This a Security Risk? (1 point)

## Short Answer

**No**, storing the **public keys** used to check code signatures in publicly readable files is **not a security risk**. In fact, it is the intended and standard practice. The security risk would only arise if the **private keys** were stored in publicly readable files.

## Detailed Reasoning

### 1. Asymmetric Cryptography Fundamentals

Code signing relies on an asymmetric key pair:

- **Private key** ($sk$): Kept secret by the developer. Used to *create* (sign) the digital signature.
- **Public key** ($pk$): Distributed to anyone who needs to *verify* signatures.

The security guarantee is that:
- Given $pk$, it is computationally infeasible to derive $sk$.
- Given $pk$, it is computationally infeasible to forge a signature on an arbitrary message.

Thus, public knowledge of $pk$ **does not weaken the signature scheme in any meaningful way**.

### 2. Why Public Keys Must Be Publicly Available

Signature verification is a **publicly auditable** operation. For code signing to be useful, anyone — users, antivirus scanners, operating systems — must be able to download the public key and verify signatures on the fly. If the public key were kept secret, no third party could independently verify the authenticity of a signed program, which defeats the entire purpose of code signing.

This is exactly how public-key infrastructure (PKI) works:
- **Certificate Authorities** publish their public keys via certificates on public key directories.
- **GPG/PGP** distributes public keys through public key servers.
- **Code-signing certificates** are distributed via OS vendor trust stores, all accessible to the public.

### 3. What *Would* Be a Security Risk?

The critical distinction is between public and private keys:

| | Stored publicly? | Security impact |
|---|---|---|
| **Private key** ($sk$) | ❌ Should be secret | If compromised, an attacker can forge signatures on **any** malicious code that passes verification. This is a catastrophic breach. |
| **Public key** ($pk$) | ✅ Must be public | No adverse effect. Verification remains sound. Signature integrity is preserved. |

### 4. Potential Concerns (and Rebuttals)

One might raise the following concerns:

- **"Can an attacker replace the public key in the public file with their own?"**
  This is a **supply-chain integrity** concern, not a risk of public availability per se. The solution is to ensure the channel by which the public key is distributed is itself authenticated (e.g., via a trusted OS vendor, a well-known URL with TLS, or a hardcoded hash). This is a separate problem from whether the key file is readable.

- **"What if an attacker replaces the file at runtime?"**
  Again, this is an integrity concern for the distribution channel, not a consequence of the key being public. The system must verify the authenticity of the key file itself (e.g., via TLS, checksums, or out-of-band verification).

## Conclusion

Storing **public** verification keys in publicly readable files is **not a security risk**. Public keys are designed for public consumption. The security of code signing depends entirely on keeping the **private signing key** secret and on authenticating the distribution channel for the public key. Conflating public-key availability with a security vulnerability would misunderstand the fundamental properties of asymmetric cryptography.
