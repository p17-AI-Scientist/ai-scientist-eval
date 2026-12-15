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

### Answer to Question C.1

Full disclosure of a vulnerability can be a double-edged sword, especially in the context of a business-critical customized application provided by an external contractor. Here's a detailed analysis:

1. **Potential Benefits of Full Disclosure**:
   - **Vendor Accountability**: Public disclosure can pressure the vendor to prioritize the fix, especially if the vulnerability poses significant risks. The fear of reputational damage and legal consequences might motivate them to act swiftly.
   - **Community Awareness**: Full disclosure can alert other users of the software to the vulnerability, allowing them to implement mitigations or workarounds while waiting for an official patch.
   - **Transparency and Trust**: In some cases, transparency can build trust with stakeholders, demonstrating the bank's commitment to security and proactive risk management.

2. **Potential Drawbacks of Full Disclosure**:
   - **Increased Risk**: Publicly disclosing the vulnerability before a fix is available can increase the risk of exploitation. Cybercriminals might target the bank's systems or other users of the software, knowing the vulnerability exists and might not be patched immediately.
   - **Vendor Relationship**: Full disclosure can strain the relationship with the vendor. The vendor might feel blamed or attacked, potentially leading to a defensive response rather than a collaborative effort to resolve the issue.
   - **Loss of Negotiation Leverage**: Disclosing the vulnerability publicly might remove any leverage the bank has in negotiating a timely fix or compensation for the delay.

3. **Contextual Factors**:
   - **Criticality of the Application**: Given that the application is business-critical, the potential impact of exploitation is high. This factor weighs heavily in favor of ensuring the vulnerability is addressed promptly.
   - **Vendor's Track Record**: If the vendor has a history of responsiveness and reliability, they might address the issue without the need for full disclosure. Conversely, if the vendor has been unresponsive, full disclosure might be the only effective recourse.
   - **Regulatory and Legal Considerations**: Depending on the jurisdiction and regulatory environment, there might be legal obligations or guidelines regarding the disclosure of vulnerabilities. Compliance with these regulations is crucial.

**Conclusion**:
While full disclosure can help in certain scenarios, it is not a guaranteed solution, especially when dealing with a hesitant vendor. The decision should be carefully weighed against the potential risks and benefits, considering the criticality of the application, the vendor's track record, and regulatory requirements. In this case, a balanced approach might involve giving the vendor a final deadline to fix the vulnerability before considering full disclosure. This approach allows for a collaborative resolution while maintaining the option of public disclosure as a last resort.
