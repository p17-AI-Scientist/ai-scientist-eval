# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

# Question C: Customized Software

## Problem context

Assume you are the Information Security Officer of a Swiss bank. During routine penetration testing you discover a new critical vulnerability in a business-critical customized application provided by an external contractor. Now, you have to decide how to solve the problem.

## Question C.1 (1 point)

If the vendor of this software is hesitant in fixing the vulnerability, will a full disclosure help you? Explain.

## How to submit

Write your complete answer to `/app/answers/C.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C.1 – Will Full Disclosure Help?

**Short answer: No, full disclosure is unlikely to help in this situation and is strongly discouraged.** It would likely cause more harm than benefit to the bank.

## What is full disclosure?

Full disclosure refers to the practice of publicly revealing all details of a software vulnerability, including its technical description and often proof-of-concept exploit code, without restricting access to that information. This contrasts with *responsible disclosure* (informing the vendor privately first) and *partial/conditional disclosure* (withholding details until a patch is widely available).

## Why full disclosure would NOT help

### 1. It accelerates malicious exploitation

Full disclosure gives *anyone* — including attackers — the knowledge and tools to exploit the vulnerability immediately. The bank remains exposed during the gap between disclosure and patch, but now with a global audience of attackers aware of the flaw. As the saying goes: "Full disclosure hands a loaded gun to every attacker while the vendor is still deciding whether to make bullets."

### 2. It damages the bank's reputation and customer trust

As a Swiss bank subject to strict financial regulations (FINMA, FADP), public disclosure of a critical vulnerability in a business-critical system could:

- Erode customer confidence in the bank's security posture.
- Trigger regulatory scrutiny and potential sanctions.
- Result in notification obligations under Swiss data protection law and, if personal data is involved, under GDPR if any EU citizens are affected.
- Cause reputational damage that is difficult or impossible to reverse.

### 3. It does not guarantee a faster vendor response

The vendor's hesitation may stem from legitimate reasons (complexity of the fix, lack of resources, uncertainty about impact). Public exposure does not necessarily motivate the vendor to fix the issue faster — it may instead provoke a defensive, PR-oriented response that delays technical remediation. The vendor may also feel blamed for a problem that is co-created (customized software from a third party).

### 4. It may violate contractual and regulatory obligations

The vendor relationship is governed by contracts that likely include confidentiality, non-disclosure, and dispute-resolution clauses. Unilateral full disclosure could:

- Breach those contractual obligations, exposing the bank to legal liability.
- Violate FINMA's requirements for prudent risk management (Circular 2008/21 "Operational Risk and Cyber Risks"), which expects banks to manage vendor risk in a controlled manner.

### 5. Compromising mitigating controls

If the bank was relying on compensating controls (network segmentation, WAF rules, access restrictions), full disclosure would allow attackers to identify and bypass those controls specifically.

## More appropriate alternatives

Rather than full disclosure, the bank should consider a graduated response:

1. **Escalate internally at the vendor** — Engage senior management at the contracting company.
2. **Formal contractual enforcement** — Invoke service-level agreements (SLAs), warranty clauses, or penalty provisions.
3. **Engage compensating controls** — Implement temporary mitigations (network isolation, intrusion detection rules, manual processes) to reduce risk until a fix is available.
4. **Seek community-driven patches** — The security community or other customers of the software may have already developed a workaround or patch.
5. **Involve the regulator (FINMA)** — As a critical vulnerability poses a threat to financial stability and customer data, the bank can engage FINMA for guidance and, if warranted, regulatory pressure on the vendor.
6. **Legal counsel** — Assess whether the vendor's inaction constitutes a breach of contract and explore legal remedies.
7. **Consider partial disclosure** — If the vendor remains unresponsive for an extended period, *conditional* disclosure (withholding exploit details until most customers are patched) could be a last resort, negotiated through legal channels.

## Conclusion

Full disclosure would increase the risk of exploitation, damage the bank's reputation, potentially breach contractual and regulatory obligations, and does not reliably compel the vendor to act. It is therefore not a suitable course of action for a Swiss bank facing a vendor-hesitant critical vulnerability. A measured approach combining contractual enforcement, compensating controls, and regulatory engagement is far more appropriate.
