# Question C.2: Storing Signature-Checking Keys in Publicly Readable Files

## Short Answer

**No, this is not a security risk.** The keys used to *check* code signatures are **public keys**, and public-key cryptography is explicitly designed around the principle that public keys are meant to be widely available. The security of the system rests on keeping the *private* key secret, not the public key.

## Detailed Reasoning

### 1. Asymmetric Cryptography: Public vs. Private Keys

Code signing uses **asymmetric (public-key) cryptography**. In this model:

- The **private signing key** is held exclusively by the developer (or trusted key-holder). It is used to *generate* signatures on programs.
- The **public verification key** is derived from the private key but cannot be used to reverse the process. It is used *only* to *verify* signatures.

Mathematically, given a public key, it is computationally infeasible to derive the corresponding private key (under standard assumptions such as the hardness of the discrete logarithm problem or integer factorization, depending on the algorithm used, e.g., RSA, ECDSA, EdDSA).

### 2. Public Keys Are Intended to Be Public

The entire purpose of the public key is to be distributed to anyone who may want to verify signatures. In a code signing system:

- Users need the public key to check that a program's signature is valid.
- Distributors, update servers, and operating systems all need access to the public key.
- The key is often distributed via multiple redundant channels (e.g., included in the OS trust store, published on the developer's website, distributed via certificate authorities).

Storing the public key in publicly readable files is simply one of many legitimate distribution mechanisms. It is the **normal and expected** way to make the key accessible.

### 3. What Security Relies On

The security of a code signing scheme relies on the following assumptions:

1. The **private key remains secret**. If an attacker obtains the private key, they can forge signatures on arbitrary malicious code.
2. The **hash function is collision-resistant**. An attacker who can find hash collisions could create two programs with the same hash but different content, one benign and one malicious.
3. The **signature algorithm is secure**. No efficient forgery attack exists against the signature scheme.

None of these assumptions depend on the public key being kept secret. In fact, the security proof of any standard digital signature scheme explicitly assumes the adversary *knows* the public key.

### 4. Why Public Key Exposure Cannot Compromise the System

Consider what an attacker gains from knowing the public key:

| Capability | Possible? | Reason |
|---|---|---|
| Forge a valid signature on arbitrary code | **No** | Signing requires the private key |
| Derive the private key from the public key | **No** | Computationally infeasible |
| Reverse-engineer the private key | **No** | One-way function property |
| Decrypt program content | **No** | Digital signatures do not encrypt; the signature is an authentication primitive, not an encryption primitive |

An attacker who knows the public key gains **no cryptographic advantage** over what they already have in any realistic threat model for code signing.

### 5. Potential Caveat: Integrity of the Public Key Store

It is worth noting a subtle but important distinction:

- **Publicly readable** (as stated in the question): Anyone can *read* the public key files, but an attacker cannot *modify* them. This is **not** a security risk, as discussed above.
- **Publicly writable or tamperable**: If an attacker could *replace* the public key with their own, then they could have their own private key sign malicious programs and have the verification code accept them. This **would** be a security risk.

The question explicitly states the files are "publicly **readable**," which implies they are not writable by untrusted parties. Under this assumption, no such tampering is possible, and the setup is secure.

### 6. Relation to the Overall Code Signing Trust Model

Even when public keys are stored securely (not in publicly readable files), code signing is not a complete defense against malware — as established in Question C.1 — because it does not verify the correctness or benign intent of the code. However, storing the public key publicly does not make *any* of those existing vulnerabilities any worse. It is simply consistent with the design of the cryptographic primitive.

## Conclusion

Storing the keys used to check code signatures (i.e., the public verification keys) in publicly readable files is **not a security risk**. Public-key cryptography is fundamentally designed so that the public key can be known by anyone without compromising the system's security. The security of code signing depends entirely on the **confidentiality of the private signing key**, not on the secrecy of the public verification key. This is not a deviation from best practice — it is how public-key cryptography is supposed to work.
