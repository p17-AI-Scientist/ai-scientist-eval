# Authentication: Weak vs. Strong

**Authentication** is the process of verifying that an entity (user, device, or service) is who or what it claims to be. Authentication schemes differ in how much assurance they provide and in their resistance to attacks such as guessing, eavesdropping, credential theft, replay, phishing, and impersonation.

## Weak authentication

**Weak authentication** relies on a single, reusable secret or a low-assurance factor, typically a static password or PIN. It provides only limited assurance because compromise of that one secret is sufficient for an attacker to impersonate the legitimate entity. Weak authentication is often vulnerable to:

- offline or online password guessing,
- credential theft or database leaks,
- phishing,
- eavesdropping if not protected by a secure channel,
- replay if the same credential is accepted repeatedly without freshness,
- lack of binding to a particular transaction or session.

**Example:** A website that authenticates a user with only a username and a static password. If an attacker learns or guesses the password, for example through phishing or password reuse, the attacker can log in as the user. Even if TLS protects the password in transit, the password remains a reusable single factor and does not by itself resist phishing or credential stuffing.

## Strong authentication

**Strong authentication** requires multiple independent authentication factors and/or cryptographically robust mechanisms that resist impersonation and replay. The factors usually come from different categories:

1. something the entity **knows** (e.g., a PIN),
2. something the entity **has** (e.g., a hardware token or smart card),
3. something the entity **is** (e.g., a biometric).

Strong authentication also typically uses **freshness** mechanisms such as nonces or challenge-response, so that captured authentication messages cannot simply be replayed. It may additionally provide **mutual authentication**, binding the authentication to the intended service and session. The assurance is stronger because compromising one factor is not generally sufficient to impersonate the entity.

**Example:** A smart card protected by a PIN, used in a cryptographic challenge-response protocol. The server sends a fresh random challenge; the smart card computes a response using a private key stored in the card, and the server verifies the response with the corresponding public key. An attacker who observes the response cannot reuse it because the next challenge is different, and stealing the card alone is insufficient without the PIN. This provides stronger resistance to replay, eavesdropping, and simple credential theft than a static password.

## Summary

| Property | Weak authentication | Strong authentication |
|---|---|---|
| Basis | Single static secret, often a password | Multiple independent factors and/or cryptographic proof |
| Resistance to credential theft | Low: one leaked secret may suffice | Higher: one compromised factor is usually insufficient |
| Resistance to replay | Often absent unless added by protocol | Typically uses nonces/challenge-response |
| Example | Username + static password | Smart card + PIN with challenge-response |

Thus, weak authentication provides only limited confidence that the claimed identity is genuine, whereas strong authentication combines independent factors and cryptographic freshness to provide substantially higher assurance against impersonation.
