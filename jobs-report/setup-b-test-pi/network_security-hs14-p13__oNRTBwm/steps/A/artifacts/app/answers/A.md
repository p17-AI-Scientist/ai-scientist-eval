# Question A: Authentication

## Weak vs. Strong Authentication

**Weak authentication** relies on a single factor that is easy to obtain, guess, or replay.  The security of the mechanism is limited by the entropy of that factor and by the difficulty an attacker faces when trying to impersonate a legitimate user.  Typical weaknesses include:
- **Low‐entropy secrets** (e.g., short passwords, PINs). 
- **Static secrets** that never change and can be reused across services.
- **No protection against replay** – the same credential can be captured and reused.
- **No binding to the physical user** – the factor can be shared or stolen.

Because an attacker can often perform offline dictionary attacks, credential‑stuffing, or simple credential theft, weak authentication provides only a modest level of assurance that the claimed identity truly belongs to the user.

**Strong authentication** combines two or more independent factors and/or employs cryptographic mechanisms that make impersonation computationally infeasible.  Characteristics of strong authentication include:
- **Multi‑factor** – something you know (password/PIN), something you have (smart‑card, token, device), and/or something you are (biometrics).
- **High‑entropy secrets** – long, random passwords or cryptographic keys.
- **Challenge‑response or time‑variant data** – prevents replay attacks (e.g., one‑time passwords, cryptographic signatures).
- **Cryptographic protection** – secrets are never transmitted in clear; they are hashed, encrypted, or used in a protocol such as TLS, Kerberos, or FIDO2.
- **Binding to the user or device** – the factor cannot be trivially transferred to a third party.

When these properties are satisfied, an adversary would need to break strong cryptographic primitives or possess multiple independent factors, which is far more difficult than guessing a password.

## Examples

| Authentication type | Example | Why it is considered weak / strong |
|---------------------|---------|-------------------------------------|
| **Weak** | **A 4‑digit ATM PIN** entered on a keypad. | The PIN has only 10,000 possible values, can be observed via shoulder‑surfing, and is reused unchanged for every transaction. An attacker can easily guess or capture it, providing little assurance of the user’s identity. |
| **Strong** | **FIDO2 (WebAuthn) password‑less login** using a hardware security key (e.g., YubiKey). | The security key stores a private **cryptographic** credential that never leaves the device. During login the server issues a challenge, the key signs it with the private key, and the signature is verified with the registered public key.  This is a **multi‑factor** approach (something you have + something you know via PIN/biometric on the device) and is resistant to phishing, replay, and credential‑theft attacks, providing high assurance of the user’s identity. |

## Rigorous Reasoning

1. **Entropy Argument** – The security of an authentication scheme can be quantified by the number of bits of entropy of the secret.  A 4‑digit PIN provides at most `log2(10⁴) ≈ 13.3` bits, which is trivially searchable with modern hardware.  In contrast, a 256‑bit asymmetric private key used in FIDO2 offers `2²⁵⁶` possible values, far beyond any feasible exhaustive search.

2. **Replay Resistance** – Weak schemes often transmit the secret in clear or reuse the same secret for every session, enabling an eavesdropper to replay it.  Strong schemes employ a fresh challenge for each authentication attempt; the response is derived from the secret and the challenge, making previous recordings useless.

3. **Factor Independence** – Strong authentication demands that compromising one factor (e.g., stealing the hardware token) does not alone grant access; an additional factor (PIN/biometric) protects the token.  Weak authentication relies on a single factor, so compromise of that factor directly yields full access.

4. **Cryptographic Assurance** – Strong methods are built on well‑studied cryptographic primitives (hash functions, digital signatures, public‑key encryption) whose security can be formally reduced to hard mathematical problems (e.g., discrete logarithm, elliptic‑curve DLP).  Weak methods lack such formal foundations and are instead vulnerable to practical attacks.

**Conclusion:**  Weak authentication provides only limited assurance due to low entropy, static secrets, and lack of replay protection, whereas strong authentication combines multiple independent factors and cryptographic mechanisms that together make impersonation computationally infeasible.  The examples above illustrate these contrasting properties.
