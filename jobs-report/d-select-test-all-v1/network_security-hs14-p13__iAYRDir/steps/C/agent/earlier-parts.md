# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: Identity, Authentication, and Anonymity (5.5 points)

## Question A: Authentication (2 points)

Explain the difference between weak and strong authentication. Give an example for each.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Question A – Authentication (2 points)

**Weak authentication** refers to an authentication mechanism that provides only a limited level of assurance about the claimed identity of a user (or device).  Its security properties are relatively easy to defeat because:

1. **Low entropy** – the credential (e.g., a short password) contains few possible values, making exhaustive guessing or dictionary attacks feasible.
2. **Single factor** – it relies on only one class of evidence (something *you* know, have, or are).
3. **No binding to context** – the verification does not depend on the environment (e.g., location, device integrity), so credential replay is trivial.

*Example*:  Using a six‑character alphanumeric password as the sole credential. An attacker can mount a brute‑force or dictionary attack, or obtain the password through phishing, and then impersonate the user.

---

**Strong authentication** is an authentication mechanism that gives a high level of assurance that the entity presenting the credential is indeed the legitimate owner.  Its characteristics include:

1. **High entropy or cryptographic hardness** – secrets are long, randomly generated, or derived from asymmetric keys, rendering offline guessing computationally infeasible.
2. **Multi‑factor** – it combines at least two independent factors (something you know, something you have, something you are).
3. **Contextual or binding checks** – may incorporate device attestation, time‑limited one‑time tokens, or cryptographic challenge‑response protocols that prevent replay.

*Example*:  A multi‑factor scheme that combines a hardware security token (e.g., a YubiKey that performs a U2F / WebAuthn public‑key challenge‑response) **plus** a user password. The token’s private key never leaves the device, and the server validates a cryptographic signature that is unique to the session, making credential theft ineffective without the physical token.

---

### Summary
- **Weak authentication** = low‑entropy, single‑factor, easy to reuse or guess (e.g., short password only).
- **Strong authentication** = high‑entropy, multi‑factor, cryptographically bound to a session or device (e.g., password + hardware token using public‑key challenge‑response).

Both definitions are given with concrete examples as required.
