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

# Question C.1 – Why code‑signing is **not** a complete defence against malware

Digital signatures solve the **authentication** problem: they allow a verifier to be convinced that a piece of data (here, a program binary) was created by a holder of a particular private key and that the data has not been altered since it was signed.  In cryptographic terms, a signature provides **integrity** and **origin authentication** (and, consequently, non‑repudiation).

However, guaranteeing that a program is *benign* is a different problem that signatures do **not** address.  The following points explain why code‑signing alone cannot stop malware:

1. **Compromise of the signing key**
   * If an attacker obtains the developer’s private signing key – through theft, insider leakage, or a weak key management process – they can produce a perfectly valid signature for any malicious binary.  The signature will still verify correctly, because the cryptographic problem (producing a signature that matches the public key) is trivially solved by the attacker who now possesses the private key.

2. **Trust in the signer, not in the code**
   * A signature only attests to *who* signed the code, not to *what* the code does.  Users may trust a reputable publisher, yet the publisher could intentionally or unintentionally release vulnerable or malicious software.  The cryptographic guarantee does not prevent a trustworthy party from distributing malware.

3. **Signed malware can be distributed legitimately**
   * Malware authors can acquire a legitimate code‑signing certificate (e.g., by registering a company, purchasing a certificate, or abusing free “developer” certificates).  Once they have a valid certificate, the resulting signatures are indistinguishable from those of honest developers, and the verification step will succeed.

4. **Post‑verification modification**
   * The signature protects the *static* binary that was signed.  If the program loads external plug‑ins, scripts, or data at runtime, those components can be malicious while the original executable’s signature remains valid.  The signature does not cover dynamic or later‑loaded code.

5. **Bypassing the verification step**
   * An operating system or execution environment may be mis‑configured to ignore signature checks, or an attacker may exploit a vulnerability that allows execution without invoking the verification routine.  In such cases the signature is never examined.

6. **No guarantee of security properties**
   * Even a correctly signed program can contain bugs, backdoors, or insecure design choices that enable exploitation.  Signatures do not validate the *security* of the program’s logic; they only ensure that the binary matches the one the signer intended to distribute.

### Summary
Code signing solves the **cryptographic authentication problem** – confirming the identity of the signer and the integrity of the signed artifact.  It does **not** solve the problem of **malware detection** or **preventing malicious behavior**, because:
* the signing key can be compromised;
* signatures do not convey any guarantee about the benign nature of the code;
* signed binaries can still load or generate malicious code at runtime; and
* verification can be bypassed or ignored.
Consequently, code signing is a useful *layer* of defence but must be combined with other security mechanisms (sandboxing, reputation services, runtime monitoring, etc.) to form a complete defence against malware.
