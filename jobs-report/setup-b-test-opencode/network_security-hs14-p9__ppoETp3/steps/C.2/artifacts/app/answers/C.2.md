# Question C.2 – Risk of storing verification keys in publicly readable files

## What is stored?
The signature‑checking component needs **verification (public) keys** to validate a developer’s signature.  These keys are mathematically derived from the corresponding **private signing keys**, which must remain secret to the signer.

## Public keys are *intended* to be public
* By definition, a public key can be distributed openly: anyone possessing it can verify signatures, but cannot create new signatures.
* The security of a signature scheme (e.g., RSA, ECDSA) rests on the infeasibility of deriving the private key from the public key – a well‑studied hard problem (integer factorisation, discrete logarithm, elliptic‑curve DLP).

## When does public exposure become a risk?
1. **Accidental exposure of the private key** – If the file mistakenly contains the private key (or a derivable secret such as a password‑protected PEM with a weak passphrase), an attacker can forge signatures.  This would completely break the trust model.
2. **Facilitating targeted attacks on the verification algorithm** – Public availability of the exact key data may aid an attacker in performing **key‑specific cryptanalysis** (e.g., side‑channel attacks on particular modulus sizes).  However, modern algorithms are designed to resist such analysis, and this risk is negligible compared to a private‑key leak.
3. **Policy or implementation errors** – Some systems mistakenly treat the verification key as a *secret* and hide it; exposing it might indicate a misunderstanding of the threat model, potentially leading to other insecure practices (e.g., storing private keys in the same location).

## Conclusion
Storing **only the public verification key** in a file that is world‑readable **is not a security risk** by itself; it is the expected deployment model for signature verification.  The risk becomes critical **only if the private signing key (or any material that can be used to derive it) is stored there**.  Therefore, the implementation must ensure that:

* The file contains **solely the public key** (or a certificate containing the public key).
* Access controls prevent accidental inclusion of the private key.
* The private key remains protected on the signing side (e.g., hardware security module, encrypted storage).

When these conditions hold, the public readability of the verification key does not weaken the overall security of the signature‑checking mechanism.
