# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

# Question C: Code Signing

## Problem context

One proposed defense against malware is code signing, where the developer ships his programs with a digital signature. The program will only run if the signature can be successfully verified beforehand.

## Question C.1 (1 point)

Why is this not a complete defense against malware? (Hint: what cryptographic problem is solved by signatures?)

## How to submit

Write your complete answer to `/app/answers/C.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C.1: Why Code Signing Is Not a Complete Defense Against Malware

## What Digital Signatures Cryptographically Guarantee

Digital signatures solve the problems of **message authentication** and **data integrity**. Specifically, a valid signature over a program $\Pi$ certifies that:

1. **Integrity**: The program has not been altered since it was signed. Any change to even a single bit would produce a different hash, and the signature would no longer verify.
2. **Authentication**: The program was signed by the holder of the corresponding private key, which is bound (via a public-key certificate chain) to a specific identity or developer.

Formally, signatures guarantee *non-repudiation* and *origin authenticity* — anyone can independently verify that the code came from the claimed source and remains unmodified.

## Why This Is Not a Complete Defense Against Malware

Signatures do **not** solve the problems of *correctness*, *benign intent*, or *behavioral safety*. A digitally signed program is still just a program, and the following vectors remain:

### 1. Signed Malware from a Compromised Developer Key

If an attacker obtains or compromises a developer's private signing key, they can produce a signature on arbitrary (malicious) code. The signature is cryptographically valid, yet the resulting program is malware. Code signing only proves the key holder approved the code — it does not prevent that key holder from being coerced, hacked, or bribed.

### 2. Legitimate Developers Can Be Malicious by Choice

A developer who legitimately possesses a valid signing key can intentionally ship malware embedded within otherwise legitimate-looking software. Signatures do not detect *intent*. Examples include:

- Supply-chain attacks such as the **SolarWinds Orion** attack, where attackers injected malicious code into a legitimate software update that was already signed by the vendor's valid key.
- Malicious insider threats, where a developer inserts backdoors, spyware, or data-exfiltration modules into their own signed release.

### 3. Vulnerabilities and Bugs Are Not Eliminated

Even code that is entirely free of malicious intent may contain:

- **Memory safety bugs** (buffer overflows, use-after-free, etc.) that can be exploited by an attacker.
- **Logical bugs** or design flaws that lead to incorrect behavior.
- **Race conditions** and concurrency errors.

Signatures provide zero assurance of correctness. A signed program can contain exploitable zero-day vulnerabilities that malware actors leverage against users.

### 4. Certificate Authority Compromise or Mis-issuance

The trust chain underlying code signing depends on certificate authorities (CAs) that verify developer identities. If a CA is compromised, coerced, or negligent, it can issue certificates to malicious actors or fail to revoke certificates when it should. This breaks the authentication guarantee at the root of the trust model.

### 5. Runtime Behavior Is Not Checked

Code signing only verifies the binary at install time. It says nothing about what the program does when it runs. Programs with legitimately signed code can:

- Steal user data or credentials.
- Mine cryptocurrency using user resources.
- Act as a backdoor or part of a botnet.
- Download and execute additional payloads at runtime (the signed binary serves as the initial trusted dropper).

### 6. Social Engineering and User Behavior

Users may:

- Ignore security warnings about expired or untrusted certificates.
- Blindly trust software from well-known vendors without question.
- Disable signature verification or install unsigned software despite warnings.

Code signing shifts the trust decision to the user, but users often lack the expertise or attention to make informed decisions.

## Summary

Digital signatures solve the cryptographic problems of **authentication** (proving the origin of code) and **integrity** (proving the code has not been tampered with). They do **not** solve the problems of:

- Detecting malicious intent in the original author.
- Verifying the absence of bugs or vulnerabilities.
- Preventing private key compromise.
- Monitoring or validating runtime behavior.
- Ensuring the correctness or safety of the software's logic.

Therefore, code signing is a *useful* defense layer within a broader security strategy, but it is far from a *complete* defense against malware.
