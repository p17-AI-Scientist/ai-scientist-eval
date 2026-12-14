# Question C.1: Why Code Signing Is Not a Complete Defense Against Malware (1 point)

## What Code Signing Actually Solves

A digital signature on a program solves two well-defined cryptographic problems:

1. **Integrity** — The signature proves that the binary has not been altered since the developer created the signature. Any modification to even a single byte of the program invalidates the signature.

2. **Authentication (non-repudiation)** — The signature cryptographically binds the program to the developer's private key, proving that the program originated from the holder of the corresponding private key. A verifier checking the signature against the developer's public key can be confident of the program's origin.

In short, code signing answers the question: *"Did this code change, and who signed it?"* It does **not** answer the question: *"Is this code benign?"*

## Why It Is Not a Complete Defense Against Malware

Code signing fails as a complete malware defense for several reasons:

### 1. Signed Malware — The "First-Party" Problem

A developer who intentionally writes malware can sign it, and the signature will be **perfectly valid**. The operating system or verification system checks only integrity and authenticity, not the semantics or behaviour of the code. If a software vendor ships a legitimate-looking product that secretly contains keyloggers, spyware, or a backdoor, every machine that trusts that vendor's signature will happily run the malware.

### 2. Compromised Signing Keys — The "Hijacked Second-Party" Problem

If an attacker steals a developer's private signing key, they can sign **their own** malware and make it appear legitimate. The signature will pass verification, even though the code was not authored by the legitimate developer. Key compromise can occur through:
- Theft of a developer's workstation
- Insider threats
- Supply-chain compromise (e.g., a build server or CI/CD pipeline is breached)

This happened in several real incidents (e.g., the 2011 Symantec private key theft), where attackers obtained Symantec's signing key and used it to sign malicious code.

### 3. No Behavioural Analysis

Digital signatures are purely **static** guarantees. They say nothing about:
- Whether the program reads private files
- Whether it connects to a remote command-and-control server
- Whether it encrypts the user's hard drive (ransomware)
- Whether it exfiltrates credentials or cryptocurrency wallet data

All of these are malware behaviours, yet they are invisible to a signature verifier.

### 4. Trust Is Not Transferable to Code Quality

Code signing conflates **provenance** with **trustworthiness**. An application that has been verified to come from a known publisher is still untrusted code if its purpose is malicious. The cryptographic guarantee is about the *message* (the bytes of the program), not about the *intent* behind it.

## Conclusion

Code signing is a **necessary but insufficient** defense. It protects against third-party tampering and unauthorized code modification, but it does not prevent malware authored by legitimate developers, signed with compromised keys, or otherwise distributed through trusted channels. A complete defense would additionally require:
- Behavioral analysis (runtime sandboxing, heuristic detection)
- Principle-of-least-privilege enforcement
- Application whitelisting or sandboxing
- Continuous monitoring and intrusion detection
