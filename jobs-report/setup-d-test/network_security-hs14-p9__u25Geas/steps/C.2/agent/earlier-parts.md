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

Code signing is a method where a developer signs their software with a digital signature. This signature is used to verify the authenticity and integrity of the software. However, code signing is not a complete defense against malware for several reasons:

1. **Trust in the Developer**: Code signing relies on the trustworthiness of the developer. If the developer themselves is malicious, they can sign and distribute malware.

2. **Private Key Compromise**: If the private key used for signing is compromised, an attacker can sign malicious software with a valid certificate, making it appear legitimate.

3. **Valid Signatures on Malicious Software**: Sometimes, legitimate software may contain vulnerabilities that can be exploited. Even if the software is signed, it can still be malicious if it contains such vulnerabilities.

4. **User Mistakes**: Users might still make mistakes, such as installing software from untrusted sources, even if it is signed.

5. **Revocation Delays**: Even if a certificate is revoked, there might be a delay before the revocation is propagated, during which malicious software can still be distributed.
